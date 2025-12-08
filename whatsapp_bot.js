/**
 * WhatsApp Bot - Silent Headless Mode with Venom-Bot
 * 
 * Features:
 * - Sends text messages silently
 * - Sends audio/voice messages
 * - Maintains session data
 * - No browser window displayed
 * - Completely free (no API keys)
 * - Uses Venom-Bot for stability
 */

const venom = require('venom-bot');
const express = require('express');
const fs = require('fs');
const path = require('path');
const QRCode = require('qrcode-terminal');

// ============================================================================
// EXPRESS SERVER SETUP
// ============================================================================
const app = express();
app.use(express.json());

// Session data directory
const sessionDir = path.join(__dirname, 'whatsapp_session');
const qrCodeFile = path.join(sessionDir, 'qrcode.txt');

if (!fs.existsSync(sessionDir)) {
    fs.mkdirSync(sessionDir, { recursive: true });
}

// ============================================================================
// WHATSAPP CLIENT SETUP - HEADLESS MODE
// ============================================================================
let whatsappClient = null;
let clientReady = false;
let clientInitializing = false;

const initializeClient = async () => {
    if (clientInitializing) {
        console.log('[Bot] Client initialization already in progress...');
        return;
    }

    clientInitializing = true;
    
    console.log('[Bot] Initializing WhatsApp client in HEADLESS mode...');
    console.log('[Bot] No browser window will be displayed');

    whatsappClient = new Client({
        authStrategy: new LocalAuth({
            clientId: 'placement_bot',
            dataPath: sessionDir
        }),
        puppeteer: {
            // HEADLESS MODE - No browser window
            headless: true,
            // Use Chrome instead of Chromium if available (faster)
            args: [
                '--no-sandbox',
                '--disable-setuid-sandbox',
                '--disable-dev-shm-usage',
                '--single-process',  // May help with stability
                '--disable-gpu'       // Disable GPU acceleration
            ]
        }
    });

    // ========================================================================
    // QR CODE - For first-time login (Terminal Display)
    // ========================================================================
    whatsappClient.on('qr', (qr) => {
        console.log('\n' + '='.repeat(70));
        console.log('[FIRST TIME SETUP] Scan QR Code below with your WhatsApp phone:');
        console.log('='.repeat(70) + '\n');
        
        // Display QR code in terminal
        QRCode.generate(qr, { small: true });
        
        // Also save to file for reference
        fs.writeFileSync(qrCodeFile, qr);
        
        console.log('\n' + '='.repeat(70));
        console.log('[IMPORTANT] QR code displayed above. Scan with your phone now.');
        console.log('[IMPORTANT] Wait for "WhatsApp is ready!" message');
        console.log('='.repeat(70) + '\n');
    });

    // ========================================================================
    // CLIENT READY - Session established
    // ========================================================================
    whatsappClient.on('ready', () => {
        clientReady = true;
        clientInitializing = false;
        console.log('\n' + '='.repeat(70));
        console.log('[*] WhatsApp is ready!');
        console.log('[*] Session saved and will persist across restarts');
        console.log('[*] Bot is running silently in headless mode');
        console.log('[*] Ready to send messages...');
        console.log('='.repeat(70) + '\n');
    });

    // ========================================================================
    // AUTHENTICATION FAILURE
    // ========================================================================
    whatsappClient.on('auth_failure', (msg) => {
        clientInitializing = false;
        clientReady = false;
        console.error('[ERROR] Authentication failed:', msg);
        console.log('[INFO] Delete whatsapp_session/placement_bot folder and restart to re-authenticate');
    });

    // ========================================================================
    // DISCONNECTION HANDLING
    // ========================================================================
    whatsappClient.on('disconnected', (reason) => {
        clientInitializing = false;
        clientReady = false;
        console.log('[WARNING] WhatsApp disconnected:', reason);
        console.log('[INFO] Attempting to reconnect...');
        
        // Attempt reconnection after 5 seconds
        setTimeout(() => {
            if (!clientReady) {
                console.log('[Bot] Reconnecting...');
                initializeClient();
            }
        }, 5000);
    });

    // ========================================================================
    // MESSAGE ACKNOWLEDGMENT
    // ========================================================================
    whatsappClient.on('message', msg => {
        // Optional: Log incoming messages for debugging
        if (msg.fromMe === false) {
            console.log(`[Incoming] ${msg.from}: ${msg.body}`);
        }
    });

    // Initialize the client
    whatsappClient.initialize();
};

// ============================================================================
// API ENDPOINTS
// ============================================================================

/**
 * POST /api/send-message
 * Send a text message via WhatsApp
 * 
 * Body: {
 *   phone: "91XXXXXXXXXX" or "XX-XXXXXXXXXX",
 *   message: "Message text"
 * }
 */
app.post('/api/send-message', async (req, res) => {
    try {
        if (!clientReady) {
            return res.status(503).json({
                success: false,
                error: 'WhatsApp client not ready. Please initialize first.'
            });
        }

        const { phone, message } = req.body;

        if (!phone || !message) {
            return res.status(400).json({
                success: false,
                error: 'Phone and message are required'
            });
        }

        // Format phone number: remove special characters, ensure country code
        let formattedPhone = phone.replace(/\D/g, '');
        if (!formattedPhone.startsWith('91')) {
            formattedPhone = '91' + formattedPhone;
        }
        const chatId = formattedPhone + '@c.us';

        console.log(`[Send] Sending message to ${phone}...`);
        
        await whatsappClient.sendMessage(chatId, message);
        
        console.log(`[[*]] Message sent to ${phone}`);
        res.json({
            success: true,
            message: 'Message sent successfully',
            phone: phone
        });

    } catch (error) {
        console.error('[ERROR] Send message failed:', error.message);
        res.status(500).json({
            success: false,
            error: error.message
        });
    }
});

/**
 * POST /api/send-audio
 * Send an audio/voice message via WhatsApp
 * 
 * Body: {
 *   phone: "91XXXXXXXXXX",
 *   audioPath: "/path/to/audio.mp3" or base64 data,
 *   caption: "Optional caption"
 * }
 */
app.post('/api/send-audio', async (req, res) => {
    try {
        if (!clientReady) {
            return res.status(503).json({
                success: false,
                error: 'WhatsApp client not ready'
            });
        }

        const { phone, audioPath, caption } = req.body;

        if (!phone || !audioPath) {
            return res.status(400).json({
                success: false,
                error: 'Phone and audioPath are required'
            });
        }

        // Format phone number
        let formattedPhone = phone.replace(/\D/g, '');
        if (!formattedPhone.startsWith('91')) {
            formattedPhone = '91' + formattedPhone;
        }
        const chatId = formattedPhone + '@c.us';

        console.log(`[Send] Sending audio to ${phone}...`);

        // Check if audio file exists
        if (!fs.existsSync(audioPath)) {
            return res.status(400).json({
                success: false,
                error: `Audio file not found: ${audioPath}`
            });
        }

        // Create media object from file
        const media = MessageMedia.fromFilePath(audioPath);

        // Send audio as voice message
        await whatsappClient.sendMessage(chatId, media, { 
            sendAudioAsVoice: true,
            caption: caption || ''
        });

        console.log(`[[*]] Audio sent to ${phone}`);
        res.json({
            success: true,
            message: 'Audio sent successfully',
            phone: phone
        });

    } catch (error) {
        console.error('[ERROR] Send audio failed:', error.message);
        res.status(500).json({
            success: false,
            error: error.message
        });
    }
});

/**
 * GET /api/status
 * Check if WhatsApp is ready
 */
app.get('/api/status', (req, res) => {
    res.json({
        ready: clientReady,
        initialized: clientInitializing || clientReady,
        message: clientReady ? 'Ready' : 'Initializing...'
    });
});

/**
 * POST /api/initialize
 * Manually trigger client initialization
 */
app.post('/api/initialize', async (req, res) => {
    if (clientInitializing) {
        return res.status(400).json({
            success: false,
            error: 'Client initialization already in progress'
        });
    }

    if (clientReady) {
        return res.status(400).json({
            success: false,
            error: 'Client already ready'
        });
    }

    try {
        initializeClient();
        res.json({
            success: true,
            message: 'Initialization started. Check terminal for QR code.'
        });
    } catch (error) {
        res.status(500).json({
            success: false,
            error: error.message
        });
    }
});

/**
 * POST /api/logout
 * Logout and clear session
 */
app.post('/api/logout', async (req, res) => {
    try {
        if (whatsappClient) {
            await whatsappClient.logout();
            
            // Clear session data
            const sessionPath = path.join(sessionDir, 'placement_bot');
            if (fs.existsSync(sessionPath)) {
                fs.rmSync(sessionPath, { recursive: true, force: true });
            }
            
            clientReady = false;
            clientInitializing = false;
        }

        res.json({
            success: true,
            message: 'Logged out successfully. Session cleared.'
        });

    } catch (error) {
        res.status(500).json({
            success: false,
            error: error.message
        });
    }
});

// ============================================================================
// START SERVER AND BOT
// ============================================================================

const PORT = process.env.PORT || 5001;

const server = app.listen(PORT, () => {
    console.log('\n' + '='.repeat(70));
    console.log('[*] WhatsApp Bot Server Started');
    console.log('='.repeat(70));
    console.log(`[*] API Server: http://localhost:${PORT}`);
    console.log('');
    console.log('Available Endpoints:');
    console.log('  POST /api/send-message     - Send text message');
    console.log('  POST /api/send-audio       - Send audio/voice message');
    console.log('  GET  /api/status           - Check bot status');
    console.log('  POST /api/initialize       - Initialize WhatsApp');
    console.log('  POST /api/logout           - Logout and clear session');
    console.log('');
    console.log('Session Data: ' + sessionDir);
    console.log('Mode: HEADLESS (No browser window)');
    console.log('='.repeat(70) + '\n');

    // Start WhatsApp client initialization
    initializeClient();
});

// ============================================================================
// GRACEFUL SHUTDOWN
// ============================================================================

process.on('SIGINT', async () => {
    console.log('\n[Bot] Shutting down gracefully...');
    if (whatsappClient) {
        await whatsappClient.destroy();
    }
    server.close(() => {
        console.log('[Bot] Server closed');
        process.exit(0);
    });
});

// Export for potential module usage
module.exports = { whatsappClient, clientReady };

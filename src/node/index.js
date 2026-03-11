/**
 * WhatsApp Bot - Complete Automation with whatsapp-web.js
 * Production-ready headless bot with session persistence
 * 
 * Features:
 * - LocalAuth for session persistence (no repeated QR scans)
 * - Full headless mode (no visible browser)
 * - Express API server
 * - Text and audio message support
 * - Windows compatible
 * - Production error handling
 */

const { Client, LocalAuth, MessageMedia } = require('whatsapp-web.js');
const express = require('express');
const fs = require('fs');
const path = require('path');
const qrcode = require('qrcode-terminal');

// Load environment variables from .env file (now in root)
require('dotenv').config({ path: path.join(__dirname, '../../.env') });

// ============================================================================
// CONFIGURATION
// ============================================================================

const PORT = process.env.PORT || 3000;
const SESSION_DIR = path.join(__dirname, '.wwebjs_auth');
const LOGS_DIR = path.join(__dirname, 'logs');

// Ensure logs directory exists
if (!fs.existsSync(LOGS_DIR)) {
    fs.mkdirSync(LOGS_DIR, { recursive: true });
}

// ============================================================================
// LOGGING UTILITY
// ============================================================================

const log = (level, message) => {
    const timestamp = new Date().toISOString();
    const logMessage = `[${timestamp}] [${level}] ${message}`;
    console.log(logMessage);
    
    // Also write to file
    const logFile = path.join(LOGS_DIR, `bot-${new Date().toISOString().split('T')[0]}.log`);
    fs.appendFileSync(logFile, logMessage + '\n', { flag: 'a' });
};

// ============================================================================
// WHATSAPP CLIENT SETUP
// ============================================================================

let client = null;
let clientReady = false;

const initializeClient = async () => {
    try {
        log('INFO', 'Initializing WhatsApp client with whatsapp-web.js...');
        log('INFO', 'Session directory: ' + SESSION_DIR);

        client = new Client({
            authStrategy: new LocalAuth({
                clientId: 'placement_bot',
                dataPath: SESSION_DIR
            }),
            puppeteer: {
                headless: true,
                args: [
                    '--no-sandbox',
                    '--disable-setuid-sandbox',
                    '--disable-dev-shm-usage',
                    '--disable-gpu',
                    '--disable-extensions',
                    '--disable-web-security',
                    '--disable-features=IsolateOrigins',
                    '--disable-site-isolation-trials'
                ],
                executablePath: undefined // Use system Chrome
            },
            // Disable cache to avoid issues
            ffmpegPath: undefined,
            restartOnCrash: true,
            takeoverOnConflict: true,
            qrTimeoutMs: 0 // No timeout for QR code
        });

        // ====================================================================
        // QR CODE EVENT - Display when first login needed
        // ====================================================================
        client.on('qr', (qr) => {
            log('INFO', '[*] WhatsApp QR Code received - Scan with your phone');
            log('INFO', '='.repeat(70));
            
            // Display QR code in terminal
            qrcode.generate(qr, { small: true });
            
            log('INFO', '='.repeat(70));
            log('INFO', 'Scanning QR code with WhatsApp on your phone...');
        });

        // ====================================================================
        // READY EVENT - Client authenticated and ready
        // ====================================================================
        client.on('ready', () => {
            clientReady = true;
            log('SUCCESS', '[*] WhatsApp client is ready!');
            log('SUCCESS', '[*] Session authenticated and saved');
            log('SUCCESS', '[*] Bot running in headless mode (no browser window)');
            log('SUCCESS', '[*] Ready to send messages');
            log('INFO', '='.repeat(70));
        });

        // ====================================================================
        // AUTHENTICATED EVENT - Session restored
        // ====================================================================
        client.on('authenticated', () => {
            log('INFO', '[*] Session authenticated (restored from cache)');
        });

        // ====================================================================
        // AUTH FAILURE EVENT
        // ====================================================================
        client.on('auth_failure', (msg) => {
            log('ERROR', '[*] Authentication failed: ' + msg);
            clientReady = false;
        });

        // ====================================================================
        // DISCONNECTED EVENT
        // ====================================================================
        client.on('disconnected', (reason) => {
            log('WARN', '[*][*]  Client disconnected: ' + reason);
            clientReady = false;
        });

        // ====================================================================
        // MESSAGE EVENT - Log incoming messages
        // ====================================================================
        client.on('message', async (message) => {
            if (message.fromMe) return; // Ignore outgoing messages
            
            try {
                const contact = await message.getContact();
                const sender = contact.name || contact.number;
                log('MESSAGE', `[*] From ${sender}: ${message.body.substring(0, 100)}`);
            } catch (error) {
                log('ERROR', 'Error processing message: ' + error.message);
            }
        });

        // ====================================================================
        // CONNECTION LOST EVENT
        // ====================================================================
        client.on('connection_lost', () => {
            log('ERROR', '[*] Connection lost to WhatsApp');
            clientReady = false;
        });

        // ====================================================================
        // CALL EVENT
        // ====================================================================
        client.on('call', (call) => {
            log('INFO', `[*] Incoming call from ${call.peerJid}`);
        });

        // ====================================================================
        // INITIALIZE CLIENT
        // ====================================================================
        log('INFO', 'Starting WhatsApp client...');
        log('INFO', 'Launching headless browser (this may take 10-30 seconds on first run)...');
        
        await client.initialize();
        
        log('SUCCESS', 'Client initialization started');

    } catch (error) {
        log('ERROR', 'Failed to initialize client: ' + error.message);
        log('ERROR', 'Stack: ' + error.stack);
        
        // Retry after 10 seconds
        log('INFO', 'Retrying in 10 seconds...');
        setTimeout(() => {
            if (!clientReady) {
                initializeClient();
            }
        }, 10000);
    }
};

// ============================================================================
// EXPRESS API SERVER
// ============================================================================

const app = express();
app.use(express.json());
app.use(express.urlencoded({ extended: true }));

// Request logging middleware
app.use((req, res, next) => {
    log('API', `${req.method} ${req.path}`);
    next();
});

// ============================================================================
// API ENDPOINTS
// ============================================================================

/**
 * POST /send
 * Send a text message to a phone number
 * 
 * Body: {
 *   "phone": "919876543210" or "9876543210",
 *   "message": "Message text"
 * }
 */
app.post('/send', async (req, res) => {
    try {
        if (!clientReady || !client) {
            log('WARN', '[*][*]  Send request received but client not ready');
            return res.status(503).json({
                success: false,
                error: 'WhatsApp client is not ready yet. Please wait...'
            });
        }

        const { phone, message } = req.body;

        if (!phone || !message) {
            return res.status(400).json({
                success: false,
                error: 'Phone and message are required'
            });
        }

        // Format phone number
        let formattedPhone = String(phone).replace(/\D/g, '');
        
        // Add country code if not present
        if (!formattedPhone.startsWith('91') && formattedPhone.length === 10) {
            formattedPhone = '91' + formattedPhone;
        }

        const chatId = formattedPhone + '@c.us';

        log('INFO', `[*] Sending text message to ${phone}`);

        // Send message
        const result = await client.sendMessage(chatId, message);

        log('SUCCESS', `[*] Message sent to ${phone} (ID: ${result.id.id})`);
        
        res.json({
            success: true,
            message: 'Message sent successfully',
            phone: phone,
            messageId: result.id.id,
            timestamp: new Date().toISOString()
        });

    } catch (error) {
        log('ERROR', `[*] Error sending message: ${error.message}`);
        res.status(500).json({
            success: false,
            error: error.message
        });
    }
});

/**
 * POST /send-audio
 * Send an audio/voice message to a phone number
 * 
 * Body: {
 *   "phone": "919876543210",
 *   "audioPath": "/path/to/audio.mp3",
 *   "caption": "Optional caption"
 * }
 */
app.post('/send-audio', async (req, res) => {
    try {
        if (!clientReady || !client) {
            log('WARN', '[*][*]  Audio send request received but client not ready');
            return res.status(503).json({
                success: false,
                error: 'WhatsApp client is not ready yet'
            });
        }

        const { phone, audioPath, caption } = req.body;

        if (!phone || !audioPath) {
            return res.status(400).json({
                success: false,
                error: 'Phone and audioPath are required'
            });
        }

        // Check if file exists
        if (!fs.existsSync(audioPath)) {
            log('ERROR', `[*] Audio file not found: ${audioPath}`);
            return res.status(400).json({
                success: false,
                error: `Audio file not found: ${audioPath}`
            });
        }

        // Format phone number
        let formattedPhone = String(phone).replace(/\D/g, '');
        if (!formattedPhone.startsWith('91') && formattedPhone.length === 10) {
            formattedPhone = '91' + formattedPhone;
        }

        const chatId = formattedPhone + '@c.us';

        log('INFO', `[*] Sending audio message to ${phone} from ${audioPath}`);

        // Create media from file
        const media = MessageMedia.fromFilePath(audioPath);

        // Send audio message
        const result = await client.sendMessage(chatId, media, {
            caption: caption || 'Voice Message'
        });

        log('SUCCESS', `[*] Audio message sent to ${phone}`);
        
        res.json({
            success: true,
            message: 'Audio message sent successfully',
            phone: phone,
            messageId: result.id.id,
            timestamp: new Date().toISOString()
        });

    } catch (error) {
        log('ERROR', `[*] Error sending audio: ${error.message}`);
        res.status(500).json({
            success: false,
            error: error.message
        });
    }
});

/**
 * GET /status
 * Check if bot is ready
 */
app.get('/status', (req, res) => {
    res.json({
        ready: clientReady,
        status: clientReady ? 'ready' : 'initializing',
        message: clientReady ? '[*] Ready to send messages' : '[*] Initializing...',
        timestamp: new Date().toISOString()
    });
});

/**
 * GET /info
 * Get bot information
 */
app.get('/info', async (req, res) => {
    try {
        let clientInfo = null;
        
        if (clientReady && client) {
            const info = await client.getWWebVersion();
            clientInfo = {
                version: info,
                ready: true
            };
        }

        res.json({
            name: 'WhatsApp Placement Automation Bot',
            version: '1.0.0',
            library: 'whatsapp-web.js',
            clientReady: clientReady,
            clientInfo: clientInfo,
            port: PORT,
            sessionDir: SESSION_DIR,
            headless: true,
            timestamp: new Date().toISOString()
        });

    } catch (error) {
        log('ERROR', 'Error getting info: ' + error.message);
        res.status(500).json({
            success: false,
            error: error.message
        });
    }
});

/**
 * POST /logout
 * Logout and clear session
 */
app.post('/logout', async (req, res) => {
    try {
        if (client) {
            log('INFO', '[*] Logging out from WhatsApp...');
            await client.logout();
            clientReady = false;
            
            log('SUCCESS', '[*] Logged out successfully');
        }

        res.json({
            success: true,
            message: 'Logged out successfully',
            timestamp: new Date().toISOString()
        });

    } catch (error) {
        log('ERROR', 'Error logging out: ' + error.message);
        res.status(500).json({
            success: false,
            error: error.message
        });
    }
});

/**
 * GET /health
 * Health check endpoint
 */
app.get('/health', (req, res) => {
    res.json({
        status: 'ok',
        ready: clientReady,
        timestamp: new Date().toISOString()
    });
});

/**
 * 404 Handler
 */
app.use((req, res) => {
    res.status(404).json({
        error: 'Endpoint not found',
        path: req.path,
        method: req.method
    });
});

// ============================================================================
// ERROR HANDLING
// ============================================================================

process.on('unhandledRejection', (reason, promise) => {
    log('ERROR', `Unhandled Rejection at ${promise}: ${reason}`);
});

process.on('uncaughtException', (error) => {
    log('ERROR', 'Uncaught Exception: ' + error.message);
    log('ERROR', error.stack);
});

// ============================================================================
// SERVER STARTUP
// ============================================================================

const server = app.listen(PORT, () => {
    log('INFO', '\n' + '='.repeat(70));
    log('INFO', '[*] WhatsApp Automation Bot - whatsapp-web.js');
    log('INFO', '='.repeat(70));
    log('INFO', `[*] API Server: http://localhost:${PORT}`);
    log('INFO', '');
    log('INFO', 'Available Endpoints:');
    log('INFO', '  POST /send              - Send text message');
    log('INFO', '  POST /send-audio        - Send audio/voice message');
    log('INFO', '  GET  /status            - Check bot status');
    log('INFO', '  GET  /info              - Bot information');
    log('INFO', '  POST /logout            - Logout from WhatsApp');
    log('INFO', '  GET  /health            - Health check');
    log('INFO', '');
    log('INFO', `Session: ${SESSION_DIR}`);
    log('INFO', 'Mode: HEADLESS (No visible browser)');
    log('INFO', '='.repeat(70));
    log('INFO', '');
    
    // Initialize bot
    initializeClient();
});

// ============================================================================
// GRACEFUL SHUTDOWN
// ============================================================================

const gracefulShutdown = async (signal) => {
    log('INFO', `\nReceived ${signal}, shutting down gracefully...`);
    
    try {
        if (client && clientReady) {
            log('INFO', 'Destroying WhatsApp client...');
            await client.destroy();
        }
    } catch (error) {
        log('ERROR', 'Error destroying client: ' + error.message);
    }
    
    server.close(() => {
        log('INFO', 'HTTP server closed');
        process.exit(0);
    });
    
    // Force exit after 10 seconds
    setTimeout(() => {
        log('ERROR', 'Force closing...');
        process.exit(1);
    }, 10000);
};

process.on('SIGINT', () => gracefulShutdown('SIGINT'));
process.on('SIGTERM', () => gracefulShutdown('SIGTERM'));

// ============================================================================
// EXPORTS
// ============================================================================

module.exports = { client, clientReady, initializeClient };

#!/usr/bin/env node
// Zero-dependency Node 20+ MCP client example: strict JSON-RPC 2.0 + MCP initialize handshake + 60s alpha tape & Kalshi vs. sportsbook scanner.

const MCP_URL = 'https://mcp.sharksnip.com/mcp';
const CLIENT_PROTOCOL_VERSION = '2025-11-25';
let negotiatedProtocolVersion = null;
let nextId = 1;

function buildHeaders() {
	const headers = {
		'content-type': 'application/json',
		accept: 'application/json, text/event-stream',
		'user-agent': 'open-sports-mcp-example/1.4'
	};
	if (negotiatedProtocolVersion) {
		headers['MCP-Protocol-Version'] = negotiatedProtocolVersion;
	}
	return headers;
}

async function rpc(method, params = {}) {
	const reqId = nextId++;
	const res = await fetch(MCP_URL, {
		method: 'POST',
		headers: buildHeaders(),
		body: JSON.stringify({ jsonrpc: '2.0', id: reqId, method, params })
	});
	if (!res.ok) {
		throw new Error(`MCP HTTP ${res.status} calling ${method}`);
	}
	const raw = await res.text();
	const dataLine = raw.split('\n').find((l) => l.startsWith('data: '));
	const parsed = JSON.parse(dataLine ? dataLine.slice(6) : raw);
	if (!parsed || typeof parsed !== 'object' || parsed.jsonrpc !== '2.0') {
		throw new Error(`Malformed JSON-RPC response for ${method}: invalid jsonrpc version`);
	}
	if (parsed.id !== reqId) {
		throw new Error(
			`Malformed JSON-RPC response for ${method}: expected id=${reqId}, got ${String(parsed.id)}`
		);
	}
	if (parsed.error !== undefined && parsed.error !== null) {
		throw new Error(
			`MCP JSON-RPC error (${parsed.error.code ?? 'unknown'}): ${parsed.error.message ?? JSON.stringify(parsed.error)}`
		);
	}
	if (
		!Object.prototype.hasOwnProperty.call(parsed, 'result') ||
		!parsed.result ||
		typeof parsed.result !== 'object' ||
		Array.isArray(parsed.result)
	) {
		throw new Error(`Malformed JSON-RPC response for ${method}: missing result object`);
	}
	return parsed.result;
}

async function notify(method, params = {}) {
	const res = await fetch(MCP_URL, {
		method: 'POST',
		headers: buildHeaders(),
		body: JSON.stringify({ jsonrpc: '2.0', method, params })
	});
	if (!res.ok && res.status !== 202 && res.status !== 204) {
		throw new Error(`MCP HTTP ${res.status} sending notification ${method}`);
	}
}

async function initializeMcp() {
	const initResult = await rpc('initialize', {
		protocolVersion: CLIENT_PROTOCOL_VERSION,
		capabilities: {},
		clientInfo: { name: 'open-sports-mcp-example', version: '1.4.0' }
	});
	if (typeof initResult.protocolVersion !== 'string' || initResult.protocolVersion.trim() === '') {
		throw new Error('Malformed MCP initialize response: missing negotiated protocolVersion');
	}
	negotiatedProtocolVersion = initResult.protocolVersion;
	await notify('notifications/initialized', {});
}

async function callMcpTool(name, args = {}) {
	const result = await rpc('tools/call', { name, arguments: args });
	const text = result?.content?.[0]?.text;
	if (result?.isError) {
		throw new Error(`MCP tool ${name} returned error: ${text ?? JSON.stringify(result)}`);
	}
	if (typeof text === 'string') {
		try {
			return JSON.parse(text);
		} catch {
			return { text };
		}
	}
	return result;
}

await initializeMcp();

const [tape, exchange] = await Promise.all([
	callMcpTool('get_realtime_alpha_tape', { sport: 'all', limit: 5 }),
	callMcpTool('get_exchange_vs_sportsbook_odds', {})
]);

console.log('=== REALTIME ALPHA TAPE (60s) ===');
console.log(JSON.stringify(tape, null, 2).slice(0, 1000));
console.log('\n=== EXCHANGE VS SPORTSBOOK ODDS ===');
console.log(JSON.stringify(exchange, null, 2).slice(0, 1000));
console.log('\nInteractive web boards: https://sharksnip.com/picks/nfl | https://sharksnip.com/mcp');

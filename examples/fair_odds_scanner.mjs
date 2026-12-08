#!/usr/bin/env node
// Zero-dependency Node 20+ fair odds & exchange vs. sportsbook scanner via mcp.sharksnip.com

const MCP_URL = 'https://mcp.sharksnip.com';

async function callMcp(name, args = {}) {
	const res = await fetch(MCP_URL, {
		method: 'POST',
		headers: {
			'content-type': 'application/json',
			accept: 'application/json, text/event-stream',
			'user-agent': 'open-sports-mcp-example/1.0'
		},
		body: JSON.stringify({
			jsonrpc: '2.0',
			id: 1,
			method: 'tools/call',
			params: { name, arguments: args }
		})
	});
	const raw = await res.text();
	const dataLine = raw.split('\n').find((l) => l.startsWith('data: '));
	const parsed = JSON.parse(dataLine ? dataLine.slice(6) : raw);
	const text = parsed?.result?.content?.[0]?.text;
	if (typeof text === 'string') {
		try {
			return JSON.parse(text);
		} catch {
			return { text };
		}
	}
	return parsed;
}

const [pulse, exchange] = await Promise.all([
	callMcp('get_live_market_pulse', {}),
	callMcp('get_exchange_vs_sportsbook_odds', {})
]);

console.log('=== LIVE MARKET PULSE ===');
console.log(JSON.stringify(pulse, null, 2).slice(0, 1000));
console.log('\n=== EXCHANGE VS SPORTSBOOK ODDS ===');
console.log(JSON.stringify(exchange, null, 2).slice(0, 1000));
console.log('\nFull interactive web board (free live account): https://sharksnip.com/signup?plan=free');

#!/usr/bin/env node
// Zero-dependency Node 20+ example: evaluate EV, edge decay, Kelly stake, bankroll percentiles & ruin risk via Shark Snip Monte API.

const params = new URLSearchParams({
	fairProb: '0.58',
	bookOdds: '-110',
	bankroll: '1000',
	kellyFraction: '0.25',
	numBets: '100',
	edgeDecayBps: '25',
	holdPct: '4.5',
	seed: '42'
});

const url = `https://sharksnip.com/api/v1/public/monte/evaluate?${params.toString()}`;
const res = await fetch(url, {
	headers: { 'user-agent': 'open-sports-mcp-example/1.2' }
});

if (!res.ok) {
	throw new Error(`Monte API HTTP ${res.status}: ${await res.text()}`);
}

const data = await res.json();
console.log('=== SHARK SNIP MONTE EXECUTION EVALUATION ===');
console.log(JSON.stringify(data, null, 2).slice(0, 1400));
console.log(
	'\nInteractive browser simulator: https://sharksnip.com/desk/tools/execution-simulator'
);

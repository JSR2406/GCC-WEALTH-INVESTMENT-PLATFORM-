import assert from 'node:assert/strict';
const base = 'http://127.0.0.1:3000';
let count = 0;
for (const path of ['/api/v1/banks','/api/v1/goals','/api/v1/portfolio/summary','/api/v1/tax/reports']) {
    const response = await fetch(base + path);
    assert.equal(response.status, 200);
    const body = await response.json();
    assert.equal(body.data_mode, 'synthetic');
    assert.equal(body.live_data, false);
    assert.equal(body.freshness, 'not_live');
    count++;
}
for (const path of ['/api/v1/auth/login','/api/v1/auth/refresh','/api/v1/auth/logout','/api/v1/fees/charge','/api/v1/documents/upload','/api/v1/goals']) {
    const response = await fetch(base + path, {method:'POST', headers:{'content-type':'application/json'}, body: JSON.stringify({refresh_token:'synthetic-invalid'})});
    assert.equal(response.status,403);
    assert.equal((await response.json()).code,'SANDBOX_READ_ONLY');
    count++;
}
for (const path of ['/fab','/hsbc','/rajhi','/fab/login','/fab/kyc/documents','/fab/settings','/fab/tax/fatca']) {
    const response = await fetch(base + path);
    assert.equal(response.status,200);
    assert.match(await response.text(),/Public synthetic sandbox/);
    count++;
}
for (const path of ['/fab/portfolio/accounts/unknown','/fab/goals/unknown']) {
    const response = await fetch(base + path);
    const html = await response.text();
    assert.ok(response.status === 404 || html.includes('NEXT_HTTP_ERROR_FALLBACK;404'));
    count++;
}
console.log(`${count} local frontend smoke cases passed`);

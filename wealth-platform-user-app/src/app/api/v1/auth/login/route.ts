import { NextResponse } from 'next/server';

export async function POST() {
    return NextResponse.json({ code: 'SANDBOX_ONLY', message: 'Authentication is disabled in this public sample.' }, { status: 403, headers: { 'Cache-Control': 'no-store' } });
}

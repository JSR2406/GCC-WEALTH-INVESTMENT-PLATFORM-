import { NextRequest, NextResponse } from 'next/server';

export function middleware(request: NextRequest) {
    if (!['GET', 'HEAD', 'OPTIONS'].includes(request.method)) {
        return NextResponse.json({ code: 'SANDBOX_READ_ONLY', message: 'Credentials, payments and writes are disabled.' }, { status: 403, headers: { 'Cache-Control': 'no-store' } });
    }
    const response = NextResponse.next();
    response.headers.set('Cache-Control', 'no-store');
    response.headers.set('X-Data-Mode', 'synthetic-sandbox');
    return response;
}

export const config = { matcher: '/api/:path*' };

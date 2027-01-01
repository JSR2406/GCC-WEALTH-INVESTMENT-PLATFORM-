import { NextRequest, NextResponse } from 'next/server';

export async function GET(request: NextRequest) {
    return NextResponse.json({
        data_mode: "synthetic", live_data: false, freshness: "not_live", as_of: "2026-01-30",
        reports: [
            {
                type: 'fatca',
                name: 'FATCA Report 2025',
                status: 'sample_only',
                deadline: '2026-03-31',
                description: 'Foreign Account Tax Compliance Act reporting',
            },
            {
                type: 'crs',
                name: 'CRS Report 2025',
                status: 'sample_only',
                deadline: '2026-06-30',
                description: 'Common Reporting Standard for tax information',
            },
        ],
        zakat: {
            enabled: true,
            zakatable_wealth: 575000,
            illustrative_amount: 14375,
            nisab_threshold: 5500,
            gold_nisab: 87.48,
            silver_nisab: 612.36,
        },
    });
}

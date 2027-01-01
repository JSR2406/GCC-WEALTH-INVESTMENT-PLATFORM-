import Link from 'next/link';

export default async function SandboxPage({ params }: { params: Promise<{tenant: string}> }) {
    const { tenant } = await params;
    return <section className="max-w-3xl mx-auto bg-white rounded-xl border p-8 space-y-4">
        <p className="text-sm font-semibold text-amber-800">Read-only sample</p>
        <h1 className="text-2xl font-bold">Sample FATCA reporting</h1>
        <p>This is a reporting concept, not a tax filing or determination. Live records, certified reports, payments and submissions are unavailable.</p>
        <Link href={`/${tenant}`} className="text-blue-700 underline">Return to sample dashboard</Link>
    </section>;
}

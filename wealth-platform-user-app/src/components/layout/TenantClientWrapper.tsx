'use client';

import Link from 'next/link';

interface TenantClientWrapperProps {
    children: React.ReactNode;
    config: {
        slug: string;
        name: string;
        branding: {
            primary_color: string;
            secondary_color: string;
            app_name: string;
        };
    };
    navLinks: Array<{ href: string; label: string; icon: string }>;
}

export default function TenantClientWrapper({
    children,
    config,
    navLinks
}: TenantClientWrapperProps) {
    return (
        <>
            <div className="min-h-screen bg-gray-50">
                {/* Top Navigation */}
                <header
                    className="sticky top-0 z-50 bg-white shadow-sm border-b"
                    style={{ borderColor: `${config.branding.primary_color}20` }}
                >
                    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
                        <div className="flex justify-between items-center h-16">
                            {/* Logo & App Name */}
                            <Link href={`/${config.slug}`} className="flex items-center gap-3">
                                <div
                                    className="w-10 h-10 rounded-lg flex items-center justify-center text-white font-bold text-lg"
                                    style={{ backgroundColor: config.branding.primary_color }}
                                >
                                    {config.name.charAt(0)}
                                </div>
                                <span
                                    className="text-xl font-semibold hidden sm:block"
                                    style={{ color: config.branding.secondary_color }}
                                >
                                    {config.branding.app_name}
                                </span>
                            </Link>

                            {/* Desktop Navigation */}
                            <nav className="hidden md:flex items-center gap-1">
                                {navLinks.map((link) => (
                                    <Link
                                        key={link.href}
                                        href={link.href}
                                        className="px-4 py-2 rounded-lg text-gray-600 hover:bg-gray-100 transition-colors flex items-center gap-2"
                                    >
                                        <span>{link.icon}</span>
                                        <span>{link.label}</span>
                                    </Link>
                                ))}
                            </nav>

                            {/* User Menu */}
                            <Link href="/" className="text-sm font-medium text-gray-700">Exit sample</Link>
                        </div>
                    </div>
                </header>

                {/* Main Content */}
                <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
                    {children}
                </main>

                {/* Mobile Bottom Navigation */}
                <nav className="md:hidden fixed bottom-0 left-0 right-0 bg-white border-t shadow-lg">
                    <div className="flex justify-around items-center h-16">
                        <Link
                            href={`/${config.slug}`}
                            className="flex flex-col items-center py-2 px-3 text-gray-600"
                        >
                            <span className="text-xl">🏠</span>
                            <span className="text-xs">Home</span>
                        </Link>
                        {navLinks.slice(0, 3).map((link) => (
                            <Link
                                key={link.href}
                                href={link.href}
                                className="flex flex-col items-center py-2 px-3 text-gray-600"
                            >
                                <span className="text-xl">{link.icon}</span>
                                <span className="text-xs">{link.label}</span>
                            </Link>
                        ))}
                        <Link
                            href={`/${config.slug}/settings`}
                            className="flex flex-col items-center py-2 px-3 text-gray-600"
                        >
                            <span className="text-xl">⚙️</span>
                            <span className="text-xs">More</span>
                        </Link>
                    </div>
                </nav>

                {/* Footer */}
                <footer className="bg-white border-t mt-16 pb-20 md:pb-0">
                    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
                        <div className="flex flex-col md:flex-row justify-between items-center gap-4">
                            <div className="flex items-center gap-2 text-gray-500 text-sm">
                                <span>Powered by</span>
                                <span className="font-semibold text-gray-700">GCC Wealth Platform</span>
                            </div>
                            <div className="flex gap-6 text-sm text-gray-500">
                                <Link href={`/${config.slug}/privacy`} className="hover:text-gray-700">
                                    Privacy Policy
                                </Link>
                                <Link href={`/${config.slug}/terms`} className="hover:text-gray-700">
                                    Terms of Service
                                </Link>
                                <Link href={`/${config.slug}/support`} className="hover:text-gray-700">
                                    Support
                                </Link>
                            </div>
                        </div>
                    </div>
                </footer>
            </div>
        </>
    );
}

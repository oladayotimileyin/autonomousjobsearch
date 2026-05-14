import Link from "next/link";
import { Sparkles } from "lucide-react";

export function Footer() {
  return (
    <footer className="border-t border-gray-200 bg-white">
      <div className="mx-auto max-w-7xl px-4 py-12 sm:px-6 lg:px-8">
        <div className="grid grid-cols-1 gap-8 md:grid-cols-4">
          <div>
            <div className="flex items-center gap-2">
              <Sparkles className="h-6 w-6 text-primary-600" />
              <span className="text-lg font-bold text-gray-900">AI Career Copilot</span>
            </div>
            <p className="mt-3 text-sm text-gray-500">
              Your AI-powered career companion for job search, resume building, and lead generation.
            </p>
          </div>

          <div>
            <h3 className="text-sm font-semibold text-gray-900">Product</h3>
            <ul className="mt-3 space-y-2">
              <li><Link href="/jobs" className="text-sm text-gray-500 hover:text-gray-900">Job Search</Link></li>
              <li><Link href="/resumes" className="text-sm text-gray-500 hover:text-gray-900">Resume Builder</Link></li>
              <li><Link href="/leads" className="text-sm text-gray-500 hover:text-gray-900">Lead Generation</Link></li>
              <li><Link href="/campaigns" className="text-sm text-gray-500 hover:text-gray-900">Campaigns</Link></li>
            </ul>
          </div>

          <div>
            <h3 className="text-sm font-semibold text-gray-900">Company</h3>
            <ul className="mt-3 space-y-2">
              <li><Link href="/about" className="text-sm text-gray-500 hover:text-gray-900">About</Link></li>
              <li><Link href="/blog" className="text-sm text-gray-500 hover:text-gray-900">Blog</Link></li>
              <li><Link href="/careers" className="text-sm text-gray-500 hover:text-gray-900">Careers</Link></li>
              <li><Link href="/contact" className="text-sm text-gray-500 hover:text-gray-900">Contact</Link></li>
            </ul>
          </div>

          <div>
            <h3 className="text-sm font-semibold text-gray-900">Legal</h3>
            <ul className="mt-3 space-y-2">
              <li><Link href="/privacy" className="text-sm text-gray-500 hover:text-gray-900">Privacy Policy</Link></li>
              <li><Link href="/terms" className="text-sm text-gray-500 hover:text-gray-900">Terms of Service</Link></li>
              <li><Link href="/cookies" className="text-sm text-gray-500 hover:text-gray-900">Cookie Policy</Link></li>
            </ul>
          </div>
        </div>

        <div className="mt-8 border-t border-gray-200 pt-8">
          <p className="text-center text-sm text-gray-400">
            &copy; {new Date().getFullYear()} AI Career Copilot. All rights reserved.
          </p>
        </div>
      </div>
    </footer>
  );
}

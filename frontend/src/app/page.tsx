import Link from "next/link";
import {
  Sparkles,
  Briefcase,
  FileText,
  BookOpen,
  Mic,
  Users,
  Mail,
  BarChart3,
  Target,
  ArrowRight,
  CheckCircle,
} from "lucide-react";
import { Footer } from "@/components/layout/footer";

const features = [
  {
    title: "AI Job Matching",
    description: "Smart algorithms match you with jobs that fit your skills and preferences.",
    icon: Briefcase,
  },
  {
    title: "Resume Builder",
    description: "Create ATS-optimized resumes with AI-powered suggestions.",
    icon: FileText,
  },
  {
    title: "Cover Letter Generator",
    description: "Generate personalized cover letters tailored to each job.",
    icon: BookOpen,
  },
  {
    title: "Interview Prep",
    description: "Practice with AI mock interviews and get instant feedback.",
    icon: Mic,
  },
  {
    title: "Lead Discovery",
    description: "Find and qualify leads automatically from multiple sources.",
    icon: Users,
  },
  {
    title: "Email Campaigns",
    description: "Build and manage automated outreach sequences.",
    icon: Mail,
  },
  {
    title: "Smart Analytics",
    description: "Track your progress with detailed insights and metrics.",
    icon: BarChart3,
  },
  {
    title: "Multi-Platform",
    description: "Search across LinkedIn, Indeed, and 10+ job boards simultaneously.",
    icon: Target,
  },
];

const pricingTiers = [
  {
    name: "Free",
    price: 0,
    description: "Get started with basic job search",
    features: [
      "5 job searches per day",
      "1 resume",
      "Basic cover letter generation",
      "5 leads per month",
      "Email support",
    ],
    cta: "Start Free",
    highlighted: false,
  },
  {
    name: "Pro",
    price: 29,
    description: "Full power for serious job seekers",
    features: [
      "Unlimited job searches",
      "Unlimited resumes",
      "AI-powered cover letters",
      "Interview preparation",
      "100 leads per month",
      "Email campaigns",
      "Priority support",
    ],
    cta: "Start Pro Trial",
    highlighted: true,
  },
  {
    name: "Enterprise",
    price: 99,
    description: "For teams and agencies",
    features: [
      "Everything in Pro",
      "Unlimited leads",
      "Advanced analytics",
      "Team collaboration",
      "Custom integrations",
      "Dedicated account manager",
      "SLA guarantee",
    ],
    cta: "Contact Sales",
    highlighted: false,
  },
];

export default function HomePage() {
  return (
    <div className="min-h-screen">
      {/* Navigation */}
      <nav className="sticky top-0 z-50 border-b border-gray-200 bg-white/80 backdrop-blur-md">
        <div className="mx-auto flex h-16 max-w-7xl items-center justify-between px-4 sm:px-6 lg:px-8">
          <div className="flex items-center gap-2">
            <Sparkles className="h-6 w-6 text-primary-600" />
            <span className="text-xl font-bold text-gray-900">AI Career Copilot</span>
          </div>
          <div className="flex items-center gap-4">
            <Link
              href="/login"
              className="text-sm font-medium text-gray-600 hover:text-gray-900"
            >
              Log in
            </Link>
            <Link
              href="/signup"
              className="rounded-md bg-primary-600 px-4 py-2 text-sm font-medium text-white hover:bg-primary-700"
            >
              Get Started
            </Link>
          </div>
        </div>
      </nav>

      {/* Hero Section */}
      <section className="relative overflow-hidden bg-gradient-to-b from-primary-50 to-white py-20 sm:py-32">
        <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
          <div className="text-center">
            <h1 className="text-4xl font-bold tracking-tight text-gray-900 sm:text-6xl">
              Your AI-Powered{" "}
              <span className="text-primary-600">Career Copilot</span>
            </h1>
            <p className="mx-auto mt-6 max-w-2xl text-lg text-gray-600">
              Find your dream job, build winning resumes, ace interviews, and
              generate leads - all powered by advanced AI that understands your
              career goals.
            </p>
            <div className="mt-10 flex items-center justify-center gap-4">
              <Link
                href="/signup"
                className="inline-flex items-center gap-2 rounded-md bg-primary-600 px-6 py-3 text-sm font-semibold text-white shadow-sm hover:bg-primary-700"
              >
                Get Started Free
                <ArrowRight className="h-4 w-4" />
              </Link>
              <Link
                href="#features"
                className="inline-flex items-center gap-2 rounded-md border border-gray-300 px-6 py-3 text-sm font-semibold text-gray-700 hover:bg-gray-50"
              >
                Learn More
              </Link>
            </div>
          </div>
        </div>
      </section>

      {/* Features Grid */}
      <section id="features" className="py-20 sm:py-32">
        <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
          <div className="text-center">
            <h2 className="text-3xl font-bold text-gray-900 sm:text-4xl">
              Everything you need to advance your career
            </h2>
            <p className="mx-auto mt-4 max-w-2xl text-lg text-gray-600">
              A comprehensive suite of AI-powered tools designed to help you at
              every stage of your career journey.
            </p>
          </div>
          <div className="mt-16 grid grid-cols-1 gap-8 sm:grid-cols-2 lg:grid-cols-4">
            {features.map((feature) => {
              const Icon = feature.icon;
              return (
                <div
                  key={feature.title}
                  className="group rounded-xl border border-gray-200 p-6 transition-all hover:border-primary-200 hover:shadow-lg"
                >
                  <div className="flex h-12 w-12 items-center justify-center rounded-lg bg-primary-50 text-primary-600 group-hover:bg-primary-100">
                    <Icon className="h-6 w-6" />
                  </div>
                  <h3 className="mt-4 text-lg font-semibold text-gray-900">
                    {feature.title}
                  </h3>
                  <p className="mt-2 text-sm text-gray-500">
                    {feature.description}
                  </p>
                </div>
              );
            })}
          </div>
        </div>
      </section>

      {/* Pricing Section */}
      <section id="pricing" className="bg-gray-50 py-20 sm:py-32">
        <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
          <div className="text-center">
            <h2 className="text-3xl font-bold text-gray-900 sm:text-4xl">
              Simple, transparent pricing
            </h2>
            <p className="mx-auto mt-4 max-w-2xl text-lg text-gray-600">
              Choose the plan that fits your needs. Start free and upgrade as you grow.
            </p>
          </div>
          <div className="mt-16 grid grid-cols-1 gap-8 md:grid-cols-3">
            {pricingTiers.map((tier) => (
              <div
                key={tier.name}
                className={`rounded-xl border p-8 ${
                  tier.highlighted
                    ? "border-primary-500 bg-white shadow-xl ring-1 ring-primary-500"
                    : "border-gray-200 bg-white"
                }`}
              >
                {tier.highlighted && (
                  <span className="mb-4 inline-block rounded-full bg-primary-100 px-3 py-1 text-xs font-semibold text-primary-700">
                    Most Popular
                  </span>
                )}
                <h3 className="text-xl font-bold text-gray-900">{tier.name}</h3>
                <p className="mt-2 text-sm text-gray-500">{tier.description}</p>
                <div className="mt-4">
                  <span className="text-4xl font-bold text-gray-900">
                    ${tier.price}
                  </span>
                  <span className="text-gray-500">/month</span>
                </div>
                <ul className="mt-6 space-y-3">
                  {tier.features.map((feature) => (
                    <li key={feature} className="flex items-start gap-2">
                      <CheckCircle className="h-5 w-5 shrink-0 text-green-500" />
                      <span className="text-sm text-gray-600">{feature}</span>
                    </li>
                  ))}
                </ul>
                <Link
                  href="/signup"
                  className={`mt-8 block w-full rounded-md py-3 text-center text-sm font-semibold ${
                    tier.highlighted
                      ? "bg-primary-600 text-white hover:bg-primary-700"
                      : "border border-gray-300 text-gray-700 hover:bg-gray-50"
                  }`}
                >
                  {tier.cta}
                </Link>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="bg-primary-600 py-20">
        <div className="mx-auto max-w-4xl px-4 text-center sm:px-6 lg:px-8">
          <h2 className="text-3xl font-bold text-white sm:text-4xl">
            Ready to supercharge your career?
          </h2>
          <p className="mx-auto mt-4 max-w-2xl text-lg text-primary-100">
            Join thousands of professionals using AI to land their dream jobs
            and grow their networks.
          </p>
          <Link
            href="/signup"
            className="mt-8 inline-flex items-center gap-2 rounded-md bg-white px-8 py-3 text-sm font-semibold text-primary-600 shadow-sm hover:bg-primary-50"
          >
            Get Started Free
            <ArrowRight className="h-4 w-4" />
          </Link>
        </div>
      </section>

      <Footer />
    </div>
  );
}

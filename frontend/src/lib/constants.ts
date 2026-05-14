import {
  Briefcase,
  FileText,
  Mail,
  Users,
  Target,
  MessageSquare,
  Settings,
  BarChart3,
  Mic,
  BookOpen,
  type LucideIcon,
} from "lucide-react";

export interface NavItem {
  title: string;
  href: string;
  icon: LucideIcon;
  badge?: string;
}

export interface NavSection {
  title: string;
  items: NavItem[];
}

export const NAV_SECTIONS: NavSection[] = [
  {
    title: "Overview",
    items: [
      { title: "Dashboard", href: "/dashboard", icon: BarChart3 },
    ],
  },
  {
    title: "Job Search",
    items: [
      { title: "Jobs", href: "/jobs", icon: Briefcase },
      { title: "Resumes", href: "/resumes", icon: FileText },
      { title: "Cover Letters", href: "/cover-letters", icon: BookOpen },
      { title: "Interviews", href: "/interviews", icon: Mic },
    ],
  },
  {
    title: "Lead Generation",
    items: [
      { title: "Leads", href: "/leads", icon: Users },
      { title: "Campaigns", href: "/campaigns", icon: Target },
      { title: "Outreach", href: "/outreach", icon: MessageSquare },
    ],
  },
  {
    title: "Account",
    items: [
      { title: "Settings", href: "/settings", icon: Settings },
    ],
  },
];

export const API_ENDPOINTS = {
  auth: {
    login: "/api/v1/auth/login",
    register: "/api/v1/auth/register",
    logout: "/api/v1/auth/logout",
    refresh: "/api/v1/auth/refresh",
    forgotPassword: "/api/v1/auth/forgot-password",
  },
  users: {
    me: "/api/v1/users/me",
    profile: "/api/v1/users/me/profile",
    update: "/api/v1/users/me",
  },
  jobs: {
    list: "/api/v1/jobs",
    search: "/api/v1/jobs/search",
    detail: (id: string) => `/api/v1/jobs/${id}`,
    save: (id: string) => `/api/v1/jobs/${id}/save`,
    apply: (id: string) => `/api/v1/jobs/${id}/apply`,
    saved: "/api/v1/jobs/saved",
    applications: "/api/v1/jobs/applications",
  },
  resumes: {
    list: "/api/v1/resumes",
    create: "/api/v1/resumes",
    detail: (id: string) => `/api/v1/resumes/${id}`,
    generate: "/api/v1/resumes/generate",
    templates: "/api/v1/resumes/templates",
  },
  coverLetters: {
    list: "/api/v1/cover-letters",
    create: "/api/v1/cover-letters",
    detail: (id: string) => `/api/v1/cover-letters/${id}`,
    generate: "/api/v1/cover-letters/generate",
  },
  interviews: {
    list: "/api/v1/interviews",
    create: "/api/v1/interviews",
    detail: (id: string) => `/api/v1/interviews/${id}`,
    mock: "/api/v1/interviews/mock",
  },
  leads: {
    list: "/api/v1/leads",
    create: "/api/v1/leads",
    detail: (id: string) => `/api/v1/leads/${id}`,
    import: "/api/v1/leads/import",
    enrich: (id: string) => `/api/v1/leads/${id}/enrich`,
  },
  campaigns: {
    list: "/api/v1/campaigns",
    create: "/api/v1/campaigns",
    detail: (id: string) => `/api/v1/campaigns/${id}`,
    start: (id: string) => `/api/v1/campaigns/${id}/start`,
    pause: (id: string) => `/api/v1/campaigns/${id}/pause`,
  },
  outreach: {
    inbox: "/api/v1/outreach/inbox",
    send: "/api/v1/outreach/send",
    templates: "/api/v1/outreach/templates",
    detail: (id: string) => `/api/v1/outreach/${id}`,
  },
  dashboard: {
    stats: "/api/v1/dashboard/stats",
    activity: "/api/v1/dashboard/activity",
  },
} as const;

export const PRICING_TIERS = [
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
] as const;

export const FEATURES = [
  {
    title: "AI Job Matching",
    description: "Smart algorithms match you with jobs that fit your skills and preferences.",
    icon: "Briefcase",
  },
  {
    title: "Resume Builder",
    description: "Create ATS-optimized resumes with AI-powered suggestions.",
    icon: "FileText",
  },
  {
    title: "Cover Letter Generator",
    description: "Generate personalized cover letters tailored to each job.",
    icon: "BookOpen",
  },
  {
    title: "Interview Prep",
    description: "Practice with AI mock interviews and get instant feedback.",
    icon: "Mic",
  },
  {
    title: "Lead Discovery",
    description: "Find and qualify leads automatically from multiple sources.",
    icon: "Users",
  },
  {
    title: "Email Campaigns",
    description: "Build and manage automated outreach sequences.",
    icon: "Mail",
  },
  {
    title: "Smart Analytics",
    description: "Track your progress with detailed insights and metrics.",
    icon: "BarChart3",
  },
  {
    title: "Multi-Platform",
    description: "Search across LinkedIn, Indeed, and 10+ job boards.",
    icon: "Target",
  },
] as const;

export const JOB_TYPES = [
  { value: "full_time", label: "Full Time" },
  { value: "part_time", label: "Part Time" },
  { value: "contract", label: "Contract" },
  { value: "freelance", label: "Freelance" },
  { value: "internship", label: "Internship" },
] as const;

export const REMOTE_TYPES = [
  { value: "remote", label: "Remote" },
  { value: "hybrid", label: "Hybrid" },
  { value: "onsite", label: "On-site" },
] as const;

export const EXPERIENCE_LEVELS = [
  { value: "entry", label: "Entry Level" },
  { value: "mid", label: "Mid Level" },
  { value: "senior", label: "Senior" },
  { value: "lead", label: "Lead" },
  { value: "executive", label: "Executive" },
] as const;

export const APPLICATION_STATUSES = [
  { value: "applied", label: "Applied", color: "bg-blue-100 text-blue-800" },
  { value: "screening", label: "Screening", color: "bg-yellow-100 text-yellow-800" },
  { value: "interview", label: "Interview", color: "bg-purple-100 text-purple-800" },
  { value: "offer", label: "Offer", color: "bg-green-100 text-green-800" },
  { value: "rejected", label: "Rejected", color: "bg-red-100 text-red-800" },
  { value: "withdrawn", label: "Withdrawn", color: "bg-gray-100 text-gray-800" },
] as const;

export const LEAD_STATUSES = [
  { value: "new", label: "New", color: "bg-blue-100 text-blue-800" },
  { value: "contacted", label: "Contacted", color: "bg-yellow-100 text-yellow-800" },
  { value: "responded", label: "Responded", color: "bg-purple-100 text-purple-800" },
  { value: "qualified", label: "Qualified", color: "bg-green-100 text-green-800" },
  { value: "converted", label: "Converted", color: "bg-emerald-100 text-emerald-800" },
  { value: "lost", label: "Lost", color: "bg-red-100 text-red-800" },
] as const;

export const DEFAULT_PAGE_SIZE = 20;

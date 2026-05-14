export interface User {
  id: string;
  email: string;
  name: string;
  avatar_url?: string;
  role: "job_seeker" | "freelancer" | "sales_pro" | "recruiter";
  plan: "free" | "pro" | "enterprise";
  created_at: string;
  updated_at: string;
}

export interface UserProfile {
  id: string;
  user_id: string;
  skills: string[];
  experience_years: number;
  target_roles: string[];
  target_industries: string[];
  target_locations: string[];
  salary_min?: number;
  salary_max?: number;
  bio?: string;
  linkedin_url?: string;
  github_url?: string;
  portfolio_url?: string;
}

export interface Job {
  id: string;
  title: string;
  company: string;
  company_logo?: string;
  location: string;
  salary_min?: number;
  salary_max?: number;
  job_type: "full_time" | "part_time" | "contract" | "freelance" | "internship";
  remote_type: "remote" | "hybrid" | "onsite";
  experience_level: "entry" | "mid" | "senior" | "lead" | "executive";
  description: string;
  requirements: string[];
  benefits: string[];
  skills: string[];
  match_score?: number;
  source: string;
  source_url: string;
  posted_at: string;
  created_at: string;
}

export interface JobApplication {
  id: string;
  job_id: string;
  job: Job;
  status: "applied" | "screening" | "interview" | "offer" | "rejected" | "withdrawn";
  applied_at: string;
  resume_id?: string;
  cover_letter_id?: string;
  notes?: string;
  next_step?: string;
  next_step_date?: string;
}

export interface SavedJob {
  id: string;
  job_id: string;
  job: Job;
  saved_at: string;
  notes?: string;
}

export interface Resume {
  id: string;
  name: string;
  template_id: string;
  content: ResumeContent;
  last_modified: string;
  created_at: string;
  pdf_url?: string;
}

export interface ResumeContent {
  personal_info: {
    name: string;
    email: string;
    phone: string;
    location: string;
    linkedin?: string;
    github?: string;
    website?: string;
  };
  summary: string;
  experience: WorkExperience[];
  education: Education[];
  skills: string[];
  projects: Project[];
  certifications: Certification[];
}

export interface WorkExperience {
  id: string;
  company: string;
  title: string;
  location: string;
  start_date: string;
  end_date?: string;
  current: boolean;
  bullets: string[];
}

export interface Education {
  id: string;
  institution: string;
  degree: string;
  field: string;
  start_date: string;
  end_date?: string;
  gpa?: string;
}

export interface Project {
  id: string;
  name: string;
  description: string;
  technologies: string[];
  url?: string;
}

export interface Certification {
  id: string;
  name: string;
  issuer: string;
  date: string;
  url?: string;
}

export interface ResumeTemplate {
  id: string;
  name: string;
  description: string;
  preview_url: string;
  category: string;
}

export interface CoverLetter {
  id: string;
  name: string;
  job_id?: string;
  job_title?: string;
  company?: string;
  content: string;
  tone: "professional" | "friendly" | "enthusiastic" | "formal";
  created_at: string;
  updated_at: string;
}

export interface InterviewPrep {
  id: string;
  job_id?: string;
  job_title: string;
  company: string;
  interview_type: "behavioral" | "technical" | "system_design" | "case_study";
  scheduled_at?: string;
  questions: InterviewQuestion[];
  tips: string[];
  created_at: string;
}

export interface InterviewQuestion {
  id: string;
  question: string;
  category: string;
  difficulty: "easy" | "medium" | "hard";
  sample_answer?: string;
  user_answer?: string;
  feedback?: string;
}

export interface MockInterview {
  id: string;
  prep_id: string;
  status: "not_started" | "in_progress" | "completed";
  score?: number;
  feedback?: string;
  duration_seconds?: number;
  started_at?: string;
  completed_at?: string;
}

export interface Lead {
  id: string;
  name: string;
  email?: string;
  phone?: string;
  company: string;
  title: string;
  linkedin_url?: string;
  location?: string;
  industry?: string;
  company_size?: string;
  score: number;
  status: "new" | "contacted" | "responded" | "qualified" | "converted" | "lost";
  source: string;
  enrichment_data?: LeadEnrichment;
  created_at: string;
  updated_at: string;
}

export interface LeadEnrichment {
  company_description?: string;
  company_revenue?: string;
  company_funding?: string;
  technologies?: string[];
  social_profiles?: Record<string, string>;
  recent_news?: string[];
}

export interface Campaign {
  id: string;
  name: string;
  status: "draft" | "active" | "paused" | "completed";
  leads_count: number;
  steps: CampaignStep[];
  stats: CampaignStats;
  created_at: string;
  updated_at: string;
}

export interface CampaignStep {
  id: string;
  order: number;
  type: "email" | "follow_up" | "linkedin" | "call";
  subject?: string;
  template: string;
  delay_days: number;
}

export interface CampaignStats {
  total_sent: number;
  opened: number;
  clicked: number;
  replied: number;
  bounced: number;
  open_rate: number;
  reply_rate: number;
}

export interface OutreachEmail {
  id: string;
  campaign_id?: string;
  lead_id: string;
  lead_name: string;
  lead_email: string;
  subject: string;
  body: string;
  status: "draft" | "scheduled" | "sent" | "opened" | "replied" | "bounced";
  sent_at?: string;
  opened_at?: string;
  replied_at?: string;
}

export interface EmailTemplate {
  id: string;
  name: string;
  subject: string;
  body: string;
  variables: string[];
  category: string;
  created_at: string;
}

export interface DashboardStats {
  jobs_matched: number;
  applications_sent: number;
  leads_found: number;
  emails_sent: number;
  interviews_scheduled: number;
  response_rate: number;
}

export interface ActivityItem {
  id: string;
  type: "job_match" | "application" | "interview" | "lead" | "email" | "campaign";
  title: string;
  description: string;
  timestamp: string;
  metadata?: Record<string, string>;
}

export interface PaginatedResponse<T> {
  items: T[];
  total: number;
  page: number;
  per_page: number;
  total_pages: number;
}

export interface ApiError {
  message: string;
  code: string;
  details?: Record<string, string[]>;
}

import { Mail, Clock, Linkedin, Phone, CheckCircle } from "lucide-react";
import type { CampaignStep } from "@/lib/types";

const stepIcons: Record<string, typeof Mail> = {
  email: Mail,
  follow_up: Mail,
  linkedin: Linkedin,
  call: Phone,
};

interface CampaignTimelineProps {
  steps: CampaignStep[];
}

export function CampaignTimeline({ steps }: CampaignTimelineProps) {
  return (
    <div className="relative">
      {steps.map((step, index) => {
        const Icon = stepIcons[step.type] || Mail;
        const isLast = index === steps.length - 1;

        return (
          <div key={step.id} className="relative flex gap-4 pb-6">
            {/* Timeline line */}
            {!isLast && (
              <div className="absolute left-4 top-8 h-full w-px bg-gray-200" />
            )}

            {/* Icon */}
            <div className="relative z-10 flex h-8 w-8 shrink-0 items-center justify-center rounded-full border-2 border-primary-200 bg-white">
              <Icon className="h-4 w-4 text-primary-600" />
            </div>

            {/* Content */}
            <div className="flex-1 pt-0.5">
              <div className="flex items-center gap-2">
                <span className="text-sm font-medium text-gray-900">
                  Step {step.order}: {step.type.replace("_", " ")}
                </span>
              </div>
              {step.subject && (
                <p className="mt-0.5 text-sm text-gray-600">{step.subject}</p>
              )}
              {step.delay_days > 0 && index > 0 && (
                <div className="mt-1 flex items-center gap-1 text-xs text-gray-400">
                  <Clock className="h-3 w-3" />
                  {step.delay_days} day{step.delay_days > 1 ? "s" : ""} after previous step
                </div>
              )}
            </div>
          </div>
        );
      })}
    </div>
  );
}

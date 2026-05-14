"use client";

import { Mail, Clock, Linkedin, Phone } from "lucide-react";
import { Badge } from "@/components/ui/badge";
import type { CampaignStep } from "@/lib/types";

const stepIcons: Record<string, typeof Mail> = {
  email: Mail,
  follow_up: Mail,
  linkedin: Linkedin,
  call: Phone,
};

interface SequenceEditorProps {
  steps: CampaignStep[];
}

export function SequenceEditor({ steps }: SequenceEditorProps) {
  return (
    <div className="space-y-2">
      {steps.map((step, index) => {
        const Icon = stepIcons[step.type] || Mail;
        return (
          <div key={step.id} className="flex items-start gap-3">
            <div className="flex flex-col items-center">
              <div className="flex h-8 w-8 items-center justify-center rounded-full bg-primary-100 text-primary-700">
                <Icon className="h-4 w-4" />
              </div>
              {index < steps.length - 1 && (
                <div className="h-8 w-px bg-gray-200" />
              )}
            </div>
            <div className="flex-1 pt-1">
              <div className="flex items-center gap-2">
                <Badge variant="secondary">Step {step.order}</Badge>
                <span className="text-sm font-medium text-gray-900">
                  {step.type.replace("_", " ")}
                </span>
              </div>
              {step.subject && (
                <p className="mt-1 text-sm text-gray-600">{step.subject}</p>
              )}
              {step.delay_days > 0 && index > 0 && (
                <div className="mt-1 flex items-center gap-1 text-xs text-gray-400">
                  <Clock className="h-3 w-3" />
                  Wait {step.delay_days} day{step.delay_days > 1 ? "s" : ""}
                </div>
              )}
            </div>
          </div>
        );
      })}
    </div>
  );
}

"use client";

import { cn } from "@/lib/utils";
import { FileText, CheckCircle } from "lucide-react";

const defaultTemplates = [
  { id: "professional", name: "Professional", description: "Clean and modern layout" },
  { id: "minimal", name: "Minimal", description: "Simple and elegant" },
  { id: "creative", name: "Creative", description: "Stand out from the crowd" },
  { id: "technical", name: "Technical", description: "Focused on skills and projects" },
  { id: "executive", name: "Executive", description: "For senior positions" },
  { id: "academic", name: "Academic", description: "For research and education" },
];

interface TemplateSelectorProps {
  selected: string;
  onSelect: (id: string) => void;
}

export function TemplateSelector({ selected, onSelect }: TemplateSelectorProps) {
  return (
    <div className="grid grid-cols-2 gap-4 sm:grid-cols-3">
      {defaultTemplates.map((template) => (
        <button
          key={template.id}
          className={cn(
            "relative flex flex-col items-center rounded-lg border-2 p-4 transition-all hover:border-primary-300",
            selected === template.id ? "border-primary-500 bg-primary-50" : "border-gray-200"
          )}
          onClick={() => onSelect(template.id)}
        >
          {selected === template.id && (
            <CheckCircle className="absolute right-2 top-2 h-5 w-5 text-primary-600" />
          )}
          <div className="flex h-20 w-full items-center justify-center rounded bg-gray-100">
            <FileText className="h-8 w-8 text-gray-400" />
          </div>
          <p className="mt-2 text-sm font-medium text-gray-900">{template.name}</p>
          <p className="text-xs text-gray-500">{template.description}</p>
        </button>
      ))}
    </div>
  );
}

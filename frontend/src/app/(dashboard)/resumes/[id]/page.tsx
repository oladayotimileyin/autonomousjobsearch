"use client";

import { useParams } from "next/navigation";
import { useApi } from "@/hooks/use-api";
import { ResumeBuilder } from "@/components/resumes/resume-builder";
import { ResumePreview } from "@/components/resumes/resume-preview";
import { AiSuggestions } from "@/components/resumes/ai-suggestions";
import { Skeleton } from "@/components/ui/skeleton";
import type { Resume } from "@/lib/types";

export default function ResumeEditorPage() {
  const params = useParams();
  const id = params.id as string;
  const { data: resume, loading } = useApi<Resume>(`/api/v1/resumes/${id}`);

  if (loading) {
    return (
      <div className="flex gap-6">
        <Skeleton className="h-[600px] flex-1" />
        <Skeleton className="h-[600px] w-96" />
      </div>
    );
  }

  if (!resume) {
    return (
      <div className="flex items-center justify-center py-20">
        <p className="text-gray-500">Resume not found</p>
      </div>
    );
  }

  return (
    <div className="space-y-4">
      <h1 className="text-2xl font-bold text-gray-900">{resume.name}</h1>

      <div className="flex gap-6">
        {/* Editor */}
        <div className="flex-1 space-y-4 overflow-y-auto">
          <ResumeBuilder resume={resume} />
        </div>

        {/* Preview & AI panel */}
        <div className="hidden w-96 shrink-0 space-y-4 xl:block">
          <ResumePreview resume={resume} />
          <AiSuggestions resumeId={resume.id} />
        </div>
      </div>
    </div>
  );
}

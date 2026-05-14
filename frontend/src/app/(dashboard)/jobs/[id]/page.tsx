"use client";

import { useParams } from "next/navigation";
import { useApi } from "@/hooks/use-api";
import { JobDetail } from "@/components/jobs/job-detail";
import { Skeleton } from "@/components/ui/skeleton";
import type { Job } from "@/lib/types";

export default function JobDetailPage() {
  const params = useParams();
  const id = params.id as string;
  const { data: job, loading, error } = useApi<Job>(`/api/v1/jobs/${id}`);

  if (loading) {
    return (
      <div className="space-y-6">
        <Skeleton className="h-10 w-64" />
        <Skeleton className="h-96 w-full" />
      </div>
    );
  }

  if (error || !job) {
    return (
      <div className="flex items-center justify-center py-20">
        <div className="text-center">
          <h2 className="text-lg font-semibold text-gray-900">Job not found</h2>
          <p className="mt-2 text-sm text-gray-500">This job listing may have been removed.</p>
        </div>
      </div>
    );
  }

  return <JobDetail job={job} />;
}

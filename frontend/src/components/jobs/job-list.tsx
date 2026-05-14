"use client";

import { Skeleton } from "@/components/ui/skeleton";
import { JobCard } from "./job-card";
import type { Job } from "@/lib/types";

interface JobListProps {
  jobs: Job[];
  loading: boolean;
  total: number;
}

export function JobList({ jobs, loading, total }: JobListProps) {
  if (loading) {
    return (
      <div className="space-y-4">
        {Array.from({ length: 5 }).map((_, i) => (
          <Skeleton key={i} className="h-40 w-full" />
        ))}
      </div>
    );
  }

  if (jobs.length === 0) {
    return (
      <div className="flex flex-col items-center justify-center py-16 text-center">
        <p className="text-lg font-medium text-gray-900">No jobs found</p>
        <p className="mt-2 text-sm text-gray-500">
          Try adjusting your search or filters.
        </p>
      </div>
    );
  }

  return (
    <div>
      <p className="mb-4 text-sm text-gray-500">
        {total} jobs found
      </p>
      <div className="space-y-4">
        {jobs.map((job) => (
          <JobCard key={job.id} job={job} />
        ))}
      </div>
    </div>
  );
}

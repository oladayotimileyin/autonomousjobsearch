"use client";

import { Bookmark } from "lucide-react";
import { useApi } from "@/hooks/use-api";
import { JobCard } from "@/components/jobs/job-card";
import { Skeleton } from "@/components/ui/skeleton";
import type { SavedJob } from "@/lib/types";

export default function SavedJobsPage() {
  const { data: savedJobs, loading } = useApi<SavedJob[]>("/api/v1/jobs/saved");

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-gray-900">Saved Jobs</h1>
        <p className="text-sm text-gray-500">Jobs you have bookmarked for later</p>
      </div>

      {loading ? (
        <div className="grid grid-cols-1 gap-4 md:grid-cols-2 lg:grid-cols-3">
          {Array.from({ length: 6 }).map((_, i) => (
            <Skeleton key={i} className="h-48 w-full" />
          ))}
        </div>
      ) : !savedJobs || savedJobs.length === 0 ? (
        <div className="flex flex-col items-center justify-center py-20">
          <Bookmark className="h-12 w-12 text-gray-300" />
          <h2 className="mt-4 text-lg font-semibold text-gray-900">No saved jobs yet</h2>
          <p className="mt-2 text-sm text-gray-500">
            Save jobs during your search to review them later.
          </p>
        </div>
      ) : (
        <div className="grid grid-cols-1 gap-4 md:grid-cols-2 lg:grid-cols-3">
          {savedJobs.map((saved) => (
            <JobCard key={saved.id} job={saved.job} saved />
          ))}
        </div>
      )}
    </div>
  );
}

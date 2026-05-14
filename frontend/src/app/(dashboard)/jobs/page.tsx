"use client";

import { useState } from "react";
import { Search } from "lucide-react";
import { Input } from "@/components/ui/input";
import { Button } from "@/components/ui/button";
import { JobList } from "@/components/jobs/job-list";
import { JobFilters } from "@/components/jobs/job-filters";
import { useApi } from "@/hooks/use-api";
import { useDebounce } from "@/hooks/use-debounce";
import type { PaginatedResponse, Job } from "@/lib/types";

export default function JobsPage() {
  const [searchQuery, setSearchQuery] = useState("");
  const [page, setPage] = useState(1);
  const [filters, setFilters] = useState<Record<string, string[]>>({});
  const debouncedQuery = useDebounce(searchQuery, 300);

  const queryParams: Record<string, string | number | boolean | undefined> = {
    q: debouncedQuery || undefined,
    page,
    per_page: 20,
  };

  // Add filter params
  Object.entries(filters).forEach(([key, values]) => {
    if (values.length > 0) {
      queryParams[key] = values.join(",");
    }
  });

  const { data, loading } = useApi<PaginatedResponse<Job>>("/api/v1/jobs/search", {
    params: queryParams,
  });

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold text-gray-900">Job Search</h1>
          <p className="text-sm text-gray-500">Find your next opportunity</p>
        </div>
      </div>

      <div className="relative">
        <Search className="absolute left-3 top-3 h-5 w-5 text-gray-400" />
        <Input
          placeholder="Search jobs by title, company, or keyword..."
          value={searchQuery}
          onChange={(e) => setSearchQuery(e.target.value)}
          className="h-12 pl-10 text-base"
        />
      </div>

      <div className="flex gap-6">
        <aside className="hidden w-64 shrink-0 lg:block">
          <JobFilters filters={filters} onFiltersChange={setFilters} />
        </aside>

        <div className="flex-1">
          <JobList
            jobs={data?.items || []}
            loading={loading}
            total={data?.total || 0}
          />

          {data && data.total_pages > 1 && (
            <div className="mt-6 flex items-center justify-center gap-2">
              <Button
                variant="outline"
                size="sm"
                disabled={page <= 1}
                onClick={() => setPage(page - 1)}
              >
                Previous
              </Button>
              <span className="text-sm text-gray-500">
                Page {page} of {data.total_pages}
              </span>
              <Button
                variant="outline"
                size="sm"
                disabled={page >= data.total_pages}
                onClick={() => setPage(page + 1)}
              >
                Next
              </Button>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

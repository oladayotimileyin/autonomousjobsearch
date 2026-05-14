"use client";

import { useParams } from "next/navigation";
import { useApi } from "@/hooks/use-api";
import { LeadDetail } from "@/components/leads/lead-detail";
import { Skeleton } from "@/components/ui/skeleton";
import type { Lead } from "@/lib/types";

export default function LeadDetailPage() {
  const params = useParams();
  const id = params.id as string;
  const { data: lead, loading } = useApi<Lead>(`/api/v1/leads/${id}`);

  if (loading) {
    return <Skeleton className="h-[600px] w-full" />;
  }

  if (!lead) {
    return (
      <div className="flex items-center justify-center py-20">
        <p className="text-gray-500">Lead not found</p>
      </div>
    );
  }

  return <LeadDetail lead={lead} />;
}

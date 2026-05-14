"use client";

import { useApi } from "@/hooks/use-api";
import { StatsCards } from "@/components/dashboard/stats-cards";
import { ActivityFeed } from "@/components/dashboard/activity-feed";
import { QuickActions } from "@/components/dashboard/quick-actions";
import { Charts } from "@/components/dashboard/charts";
import { Skeleton } from "@/components/ui/skeleton";
import type { DashboardStats, ActivityItem } from "@/lib/types";

export default function DashboardPage() {
  const { data: stats, loading: statsLoading } = useApi<DashboardStats>("/api/v1/dashboard/stats");
  const { data: activities, loading: activitiesLoading } = useApi<ActivityItem[]>("/api/v1/dashboard/activity");

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-gray-900">Dashboard</h1>
        <p className="text-sm text-gray-500">Welcome back! Here is your career overview.</p>
      </div>

      {statsLoading ? (
        <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-4">
          {Array.from({ length: 4 }).map((_, i) => (
            <Skeleton key={i} className="h-32 w-full" />
          ))}
        </div>
      ) : (
        <StatsCards stats={stats} />
      )}

      <QuickActions />

      <div className="grid grid-cols-1 gap-6 lg:grid-cols-2">
        <Charts />
        {activitiesLoading ? (
          <Skeleton className="h-80 w-full" />
        ) : (
          <ActivityFeed activities={activities || []} />
        )}
      </div>
    </div>
  );
}

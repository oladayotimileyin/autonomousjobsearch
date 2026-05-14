"use client";

import { Briefcase, Send, Users, Mail, Calendar, Target } from "lucide-react";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { formatDateTime } from "@/lib/utils";
import type { ActivityItem } from "@/lib/types";

const typeIcons: Record<string, typeof Briefcase> = {
  job_match: Briefcase,
  application: Send,
  interview: Calendar,
  lead: Users,
  email: Mail,
  campaign: Target,
};

const typeColors: Record<string, string> = {
  job_match: "bg-blue-100 text-blue-600",
  application: "bg-green-100 text-green-600",
  interview: "bg-purple-100 text-purple-600",
  lead: "bg-orange-100 text-orange-600",
  email: "bg-pink-100 text-pink-600",
  campaign: "bg-indigo-100 text-indigo-600",
};

interface ActivityFeedProps {
  activities: ActivityItem[];
}

export function ActivityFeed({ activities }: ActivityFeedProps) {
  if (activities.length === 0) {
    return (
      <Card>
        <CardHeader>
          <CardTitle>Recent Activity</CardTitle>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-gray-500 text-center py-8">
            No recent activity. Start searching for jobs!
          </p>
        </CardContent>
      </Card>
    );
  }

  return (
    <Card>
      <CardHeader>
        <CardTitle>Recent Activity</CardTitle>
      </CardHeader>
      <CardContent>
        <div className="space-y-4">
          {activities.slice(0, 10).map((activity) => {
            const Icon = typeIcons[activity.type] || Briefcase;
            const colorClass = typeColors[activity.type] || "bg-gray-100 text-gray-600";
            return (
              <div key={activity.id} className="flex items-start gap-3">
                <div className={`rounded-lg p-2 ${colorClass}`}>
                  <Icon className="h-4 w-4" />
                </div>
                <div className="flex-1 min-w-0">
                  <p className="text-sm font-medium text-gray-900">{activity.title}</p>
                  <p className="text-xs text-gray-500">{activity.description}</p>
                </div>
                <span className="shrink-0 text-xs text-gray-400">
                  {formatDateTime(activity.timestamp)}
                </span>
              </div>
            );
          })}
        </div>
      </CardContent>
    </Card>
  );
}

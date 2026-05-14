"use client";

import { Briefcase, Send, Users, Mail, TrendingUp, TrendingDown } from "lucide-react";
import { Card, CardContent } from "@/components/ui/card";
import type { DashboardStats } from "@/lib/types";

interface StatsCardsProps {
  stats: DashboardStats | null;
}

export function StatsCards({ stats }: StatsCardsProps) {
  const cards = [
    {
      title: "Jobs Matched",
      value: stats?.jobs_matched ?? 0,
      icon: Briefcase,
      trend: "+12%",
      up: true,
      color: "text-blue-600 bg-blue-50",
    },
    {
      title: "Applications Sent",
      value: stats?.applications_sent ?? 0,
      icon: Send,
      trend: "+8%",
      up: true,
      color: "text-green-600 bg-green-50",
    },
    {
      title: "Leads Found",
      value: stats?.leads_found ?? 0,
      icon: Users,
      trend: "+24%",
      up: true,
      color: "text-purple-600 bg-purple-50",
    },
    {
      title: "Emails Sent",
      value: stats?.emails_sent ?? 0,
      icon: Mail,
      trend: "-3%",
      up: false,
      color: "text-orange-600 bg-orange-50",
    },
  ];

  return (
    <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-4">
      {cards.map((card) => {
        const Icon = card.icon;
        return (
          <Card key={card.title}>
            <CardContent className="p-6">
              <div className="flex items-center justify-between">
                <div className={`rounded-lg p-2 ${card.color}`}>
                  <Icon className="h-5 w-5" />
                </div>
                <div className="flex items-center gap-1 text-xs font-medium">
                  {card.up ? (
                    <TrendingUp className="h-3 w-3 text-green-500" />
                  ) : (
                    <TrendingDown className="h-3 w-3 text-red-500" />
                  )}
                  <span className={card.up ? "text-green-600" : "text-red-600"}>
                    {card.trend}
                  </span>
                </div>
              </div>
              <div className="mt-3">
                <p className="text-2xl font-bold text-gray-900">{card.value}</p>
                <p className="text-sm text-gray-500">{card.title}</p>
              </div>
            </CardContent>
          </Card>
        );
      })}
    </div>
  );
}

import { Card, CardContent } from "@/components/ui/card";
import { Mail, MailOpen, Reply, AlertCircle } from "lucide-react";
import type { CampaignStats as CampaignStatsType } from "@/lib/types";

interface CampaignStatsProps {
  stats: CampaignStatsType;
}

export function CampaignStats({ stats }: CampaignStatsProps) {
  const metrics = [
    { label: "Total Sent", value: stats.total_sent, icon: Mail, color: "text-blue-600 bg-blue-50" },
    { label: "Opened", value: stats.opened, icon: MailOpen, color: "text-green-600 bg-green-50" },
    { label: "Replied", value: stats.replied, icon: Reply, color: "text-purple-600 bg-purple-50" },
    { label: "Bounced", value: stats.bounced, icon: AlertCircle, color: "text-red-600 bg-red-50" },
  ];

  return (
    <div className="grid grid-cols-2 gap-4 lg:grid-cols-4">
      {metrics.map((metric) => {
        const Icon = metric.icon;
        return (
          <Card key={metric.label}>
            <CardContent className="p-4">
              <div className="flex items-center gap-3">
                <div className={`rounded-lg p-2 ${metric.color}`}>
                  <Icon className="h-4 w-4" />
                </div>
                <div>
                  <p className="text-xl font-bold text-gray-900">{metric.value}</p>
                  <p className="text-xs text-gray-500">{metric.label}</p>
                </div>
              </div>
            </CardContent>
          </Card>
        );
      })}
    </div>
  );
}

"use client";

import { useParams } from "next/navigation";
import { Play, Pause, BarChart3 } from "lucide-react";
import { useApi } from "@/hooks/use-api";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { CampaignStats } from "@/components/campaigns/campaign-stats";
import { CampaignTimeline } from "@/components/campaigns/campaign-timeline";
import { Skeleton } from "@/components/ui/skeleton";
import type { Campaign } from "@/lib/types";
import api from "@/lib/api";

export default function CampaignDetailPage() {
  const params = useParams();
  const id = params.id as string;
  const { data: campaign, loading, refetch } = useApi<Campaign>(`/api/v1/campaigns/${id}`);

  const handleToggle = async () => {
    if (!campaign) return;
    const endpoint = campaign.status === "active"
      ? `/api/v1/campaigns/${id}/pause`
      : `/api/v1/campaigns/${id}/start`;
    await api.post(endpoint);
    refetch();
  };

  if (loading) {
    return <Skeleton className="h-[600px] w-full" />;
  }

  if (!campaign) {
    return <p className="py-20 text-center text-gray-500">Campaign not found</p>;
  }

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <div className="flex items-center gap-3">
            <h1 className="text-2xl font-bold text-gray-900">{campaign.name}</h1>
            <Badge variant={campaign.status === "active" ? "success" : "secondary"}>
              {campaign.status}
            </Badge>
          </div>
          <p className="text-sm text-gray-500">{campaign.leads_count} leads in this campaign</p>
        </div>
        <Button onClick={handleToggle} variant={campaign.status === "active" ? "outline" : "default"}>
          {campaign.status === "active" ? (
            <><Pause className="mr-2 h-4 w-4" /> Pause</>
          ) : (
            <><Play className="mr-2 h-4 w-4" /> Start</>
          )}
        </Button>
      </div>

      <CampaignStats stats={campaign.stats} />

      <div className="grid grid-cols-1 gap-6 lg:grid-cols-2">
        <Card>
          <CardHeader>
            <CardTitle className="flex items-center gap-2">
              <BarChart3 className="h-5 w-5" />
              Sequence
            </CardTitle>
          </CardHeader>
          <CardContent>
            <CampaignTimeline steps={campaign.steps} />
          </CardContent>
        </Card>

        <Card>
          <CardHeader>
            <CardTitle>Email Activity</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="space-y-3">
              <div className="flex justify-between text-sm">
                <span className="text-gray-500">Open Rate</span>
                <span className="font-medium">{campaign.stats.open_rate}%</span>
              </div>
              <div className="flex justify-between text-sm">
                <span className="text-gray-500">Reply Rate</span>
                <span className="font-medium">{campaign.stats.reply_rate}%</span>
              </div>
              <div className="flex justify-between text-sm">
                <span className="text-gray-500">Bounced</span>
                <span className="font-medium">{campaign.stats.bounced}</span>
              </div>
            </div>
          </CardContent>
        </Card>
      </div>
    </div>
  );
}

"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Textarea } from "@/components/ui/textarea";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { CampaignBuilder } from "@/components/campaigns/campaign-builder";
import api from "@/lib/api";

export default function NewCampaignPage() {
  const router = useRouter();
  const [name, setName] = useState("");
  const [steps, setSteps] = useState([
    { type: "email", subject: "", template: "", delay_days: 0 },
  ]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleCreate = async () => {
    if (!name) {
      setError("Please provide a campaign name");
      return;
    }
    setLoading(true);
    try {
      const result = await api.post<{ id: string }>("/api/v1/campaigns", {
        name,
        steps,
      });
      router.push(`/campaigns/${result.id}`);
    } catch {
      setError("Failed to create campaign");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="mx-auto max-w-3xl space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-gray-900">New Campaign</h1>
        <p className="text-sm text-gray-500">Build an automated outreach sequence</p>
      </div>

      {error && (
        <div className="rounded-md bg-red-50 p-3 text-sm text-red-600">{error}</div>
      )}

      <Card>
        <CardHeader>
          <CardTitle>Campaign Details</CardTitle>
        </CardHeader>
        <CardContent className="space-y-4">
          <div className="space-y-2">
            <Label htmlFor="name" required>Campaign Name</Label>
            <Input
              id="name"
              placeholder="e.g., Q1 Outreach - Product Managers"
              value={name}
              onChange={(e) => setName(e.target.value)}
            />
          </div>
        </CardContent>
      </Card>

      <CampaignBuilder steps={steps} onStepsChange={setSteps} />

      <div className="flex justify-end gap-3">
        <Button variant="outline" onClick={() => router.back()}>
          Cancel
        </Button>
        <Button onClick={handleCreate} loading={loading}>
          Create Campaign
        </Button>
      </div>
    </div>
  );
}

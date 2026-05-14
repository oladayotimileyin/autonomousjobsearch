"use client";

import { useState } from "react";
import { RefreshCw, Globe, DollarSign, Cpu, Newspaper } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import type { Lead } from "@/lib/types";
import api from "@/lib/api";

interface EnrichmentPanelProps {
  lead: Lead;
}

export function EnrichmentPanel({ lead }: EnrichmentPanelProps) {
  const [loading, setLoading] = useState(false);
  const enrichment = lead.enrichment_data;

  const handleRefresh = async () => {
    setLoading(true);
    try {
      await api.post(`/api/v1/leads/${lead.id}/enrich`);
    } catch {
      // handled
    } finally {
      setLoading(false);
    }
  };

  return (
    <Card>
      <CardHeader>
        <div className="flex items-center justify-between">
          <CardTitle className="text-base">Enrichment Data</CardTitle>
          <Button variant="outline" size="sm" onClick={handleRefresh} loading={loading}>
            <RefreshCw className="mr-2 h-4 w-4" />
            Refresh
          </Button>
        </div>
      </CardHeader>
      <CardContent>
        {!enrichment ? (
          <div className="text-center py-8">
            <Globe className="mx-auto h-8 w-8 text-gray-300" />
            <p className="mt-2 text-sm text-gray-500">
              No enrichment data yet. Click refresh to enrich this lead.
            </p>
          </div>
        ) : (
          <div className="space-y-4">
            {enrichment.company_description && (
              <div>
                <h4 className="text-sm font-medium text-gray-900 flex items-center gap-2">
                  <Globe className="h-4 w-4" /> About the Company
                </h4>
                <p className="mt-1 text-sm text-gray-600">{enrichment.company_description}</p>
              </div>
            )}

            <div className="grid grid-cols-2 gap-4">
              {enrichment.company_revenue && (
                <div>
                  <h4 className="text-sm font-medium text-gray-900 flex items-center gap-2">
                    <DollarSign className="h-4 w-4" /> Revenue
                  </h4>
                  <p className="mt-1 text-sm text-gray-600">{enrichment.company_revenue}</p>
                </div>
              )}
              {enrichment.company_funding && (
                <div>
                  <h4 className="text-sm font-medium text-gray-900">Funding</h4>
                  <p className="mt-1 text-sm text-gray-600">{enrichment.company_funding}</p>
                </div>
              )}
            </div>

            {enrichment.technologies && enrichment.technologies.length > 0 && (
              <div>
                <h4 className="text-sm font-medium text-gray-900 flex items-center gap-2">
                  <Cpu className="h-4 w-4" /> Technologies
                </h4>
                <div className="mt-1 flex flex-wrap gap-1">
                  {enrichment.technologies.map((tech) => (
                    <Badge key={tech} variant="secondary">{tech}</Badge>
                  ))}
                </div>
              </div>
            )}

            {enrichment.recent_news && enrichment.recent_news.length > 0 && (
              <div>
                <h4 className="text-sm font-medium text-gray-900 flex items-center gap-2">
                  <Newspaper className="h-4 w-4" /> Recent News
                </h4>
                <ul className="mt-1 space-y-1">
                  {enrichment.recent_news.map((news, i) => (
                    <li key={i} className="text-sm text-gray-600">- {news}</li>
                  ))}
                </ul>
              </div>
            )}
          </div>
        )}
      </CardContent>
    </Card>
  );
}

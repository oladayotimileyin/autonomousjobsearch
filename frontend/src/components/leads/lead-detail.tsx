"use client";

import { Mail, Phone, Linkedin, MapPin, Building, Target } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Avatar } from "@/components/ui/avatar";
import { LeadScoreBadge } from "./lead-score-badge";
import { EnrichmentPanel } from "./enrichment-panel";
import { getInitials } from "@/lib/utils";
import type { Lead } from "@/lib/types";
import Link from "next/link";

interface LeadDetailProps {
  lead: Lead;
}

export function LeadDetail({ lead }: LeadDetailProps) {
  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex items-start justify-between">
        <div className="flex items-start gap-4">
          <Avatar fallback={getInitials(lead.name)} size="lg" />
          <div>
            <h1 className="text-2xl font-bold text-gray-900">{lead.name}</h1>
            <p className="text-gray-600">{lead.title} at {lead.company}</p>
            <div className="mt-2 flex items-center gap-3">
              <LeadScoreBadge score={lead.score} />
              <Badge variant="secondary">{lead.status}</Badge>
            </div>
          </div>
        </div>
        <Link href="/campaigns/new">
          <Button>
            <Target className="mr-2 h-4 w-4" />
            Add to Campaign
          </Button>
        </Link>
      </div>

      <div className="grid grid-cols-1 gap-6 lg:grid-cols-3">
        {/* Contact Info */}
        <div className="lg:col-span-1 space-y-6">
          <Card>
            <CardHeader>
              <CardTitle className="text-base">Contact Info</CardTitle>
            </CardHeader>
            <CardContent className="space-y-3">
              {lead.email && (
                <div className="flex items-center gap-3 text-sm">
                  <Mail className="h-4 w-4 text-gray-400" />
                  <a href={`mailto:${lead.email}`} className="text-primary-600 hover:text-primary-700">{lead.email}</a>
                </div>
              )}
              {lead.phone && (
                <div className="flex items-center gap-3 text-sm">
                  <Phone className="h-4 w-4 text-gray-400" />
                  <span className="text-gray-700">{lead.phone}</span>
                </div>
              )}
              {lead.linkedin_url && (
                <div className="flex items-center gap-3 text-sm">
                  <Linkedin className="h-4 w-4 text-gray-400" />
                  <a href={lead.linkedin_url} target="_blank" rel="noopener noreferrer" className="text-primary-600 hover:text-primary-700">LinkedIn Profile</a>
                </div>
              )}
              {lead.location && (
                <div className="flex items-center gap-3 text-sm">
                  <MapPin className="h-4 w-4 text-gray-400" />
                  <span className="text-gray-700">{lead.location}</span>
                </div>
              )}
              <div className="flex items-center gap-3 text-sm">
                <Building className="h-4 w-4 text-gray-400" />
                <span className="text-gray-700">{lead.company}</span>
                {lead.company_size && (
                  <Badge variant="outline">{lead.company_size}</Badge>
                )}
              </div>
            </CardContent>
          </Card>
        </div>

        {/* Enrichment Data */}
        <div className="lg:col-span-2">
          <EnrichmentPanel lead={lead} />
        </div>
      </div>
    </div>
  );
}

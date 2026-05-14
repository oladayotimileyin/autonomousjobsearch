import { Building, MapPin } from "lucide-react";
import { Card, CardContent } from "@/components/ui/card";
import { Avatar } from "@/components/ui/avatar";
import { LeadScoreBadge } from "./lead-score-badge";
import { getInitials } from "@/lib/utils";
import type { Lead } from "@/lib/types";
import Link from "next/link";

interface LeadCardProps {
  lead: Lead;
}

export function LeadCard({ lead }: LeadCardProps) {
  return (
    <Link href={`/leads/${lead.id}`}>
      <Card className="cursor-pointer transition-shadow hover:shadow-md">
        <CardContent className="flex items-center gap-4 p-4">
          <Avatar fallback={getInitials(lead.name)} size="md" />
          <div className="flex-1 min-w-0">
            <p className="font-medium text-gray-900 truncate">{lead.name}</p>
            <p className="text-sm text-gray-500 truncate">{lead.title}</p>
            <div className="flex items-center gap-2 mt-1 text-xs text-gray-400">
              <span className="flex items-center gap-1">
                <Building className="h-3 w-3" /> {lead.company}
              </span>
              {lead.location && (
                <span className="flex items-center gap-1">
                  <MapPin className="h-3 w-3" /> {lead.location}
                </span>
              )}
            </div>
          </div>
          <LeadScoreBadge score={lead.score} />
        </CardContent>
      </Card>
    </Link>
  );
}

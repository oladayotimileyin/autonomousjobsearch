"use client";

import Link from "next/link";
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from "@/components/ui/table";
import { Badge } from "@/components/ui/badge";
import { Avatar } from "@/components/ui/avatar";
import { LeadScoreBadge } from "./lead-score-badge";
import { getInitials } from "@/lib/utils";
import { LEAD_STATUSES } from "@/lib/constants";
import type { Lead } from "@/lib/types";

interface LeadTableProps {
  leads: Lead[];
}

export function LeadTable({ leads }: LeadTableProps) {
  const getStatusBadge = (status: string) => {
    const config = LEAD_STATUSES.find((s) => s.value === status);
    return (
      <span className={`inline-flex items-center rounded-full px-2.5 py-0.5 text-xs font-medium ${config?.color || "bg-gray-100 text-gray-800"}`}>
        {config?.label || status}
      </span>
    );
  };

  return (
    <Table>
      <TableHeader>
        <TableRow>
          <TableHead>Name</TableHead>
          <TableHead>Company</TableHead>
          <TableHead>Title</TableHead>
          <TableHead>Score</TableHead>
          <TableHead>Status</TableHead>
          <TableHead>Source</TableHead>
        </TableRow>
      </TableHeader>
      <TableBody>
        {leads.map((lead) => (
          <TableRow key={lead.id}>
            <TableCell>
              <Link href={`/leads/${lead.id}`} className="flex items-center gap-3">
                <Avatar fallback={getInitials(lead.name)} size="sm" />
                <div>
                  <p className="font-medium text-gray-900">{lead.name}</p>
                  <p className="text-xs text-gray-500">{lead.email}</p>
                </div>
              </Link>
            </TableCell>
            <TableCell className="text-gray-600">{lead.company}</TableCell>
            <TableCell className="text-gray-600">{lead.title}</TableCell>
            <TableCell><LeadScoreBadge score={lead.score} /></TableCell>
            <TableCell>{getStatusBadge(lead.status)}</TableCell>
            <TableCell className="text-gray-500">{lead.source}</TableCell>
          </TableRow>
        ))}
      </TableBody>
    </Table>
  );
}

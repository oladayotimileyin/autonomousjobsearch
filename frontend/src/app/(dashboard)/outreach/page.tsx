"use client";

import Link from "next/link";
import { Pencil, Mail, MailOpen, Reply } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Card, CardContent } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Skeleton } from "@/components/ui/skeleton";
import { useApi } from "@/hooks/use-api";
import { formatDateTime } from "@/lib/utils";
import type { OutreachEmail } from "@/lib/types";

const statusIcons: Record<string, typeof Mail> = {
  sent: Mail,
  opened: MailOpen,
  replied: Reply,
};

export default function OutreachPage() {
  const { data: emails, loading } = useApi<OutreachEmail[]>("/api/v1/outreach/inbox");

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold text-gray-900">Outreach Inbox</h1>
          <p className="text-sm text-gray-500">Manage your email communications</p>
        </div>
        <Link href="/outreach/compose">
          <Button>
            <Pencil className="mr-2 h-4 w-4" />
            Compose
          </Button>
        </Link>
      </div>

      {loading ? (
        <div className="space-y-3">
          {Array.from({ length: 5 }).map((_, i) => (
            <Skeleton key={i} className="h-20 w-full" />
          ))}
        </div>
      ) : !emails || emails.length === 0 ? (
        <div className="flex flex-col items-center justify-center py-20">
          <Mail className="h-12 w-12 text-gray-300" />
          <h2 className="mt-4 text-lg font-semibold text-gray-900">No emails yet</h2>
          <p className="mt-2 text-sm text-gray-500">Start by composing an outreach email.</p>
        </div>
      ) : (
        <div className="space-y-2">
          {emails.map((email) => {
            const Icon = statusIcons[email.status] || Mail;
            return (
              <Link key={email.id} href={`/outreach/${email.id}`}>
                <Card className="cursor-pointer transition-shadow hover:shadow-md">
                  <CardContent className="flex items-center gap-4 p-4">
                    <Icon className="h-5 w-5 shrink-0 text-gray-400" />
                    <div className="flex-1 min-w-0">
                      <div className="flex items-center gap-2">
                        <span className="font-medium text-gray-900 truncate">{email.lead_name}</span>
                        <Badge variant="secondary" className="shrink-0">{email.status}</Badge>
                      </div>
                      <p className="text-sm text-gray-600 truncate">{email.subject}</p>
                    </div>
                    <span className="text-xs text-gray-400 shrink-0">
                      {email.sent_at ? formatDateTime(email.sent_at) : "Draft"}
                    </span>
                  </CardContent>
                </Card>
              </Link>
            );
          })}
        </div>
      )}
    </div>
  );
}

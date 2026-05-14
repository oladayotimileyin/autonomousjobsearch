"use client";

import { useApi } from "@/hooks/use-api";
import { Badge } from "@/components/ui/badge";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from "@/components/ui/table";
import { Skeleton } from "@/components/ui/skeleton";
import { formatDate } from "@/lib/utils";
import { APPLICATION_STATUSES } from "@/lib/constants";
import type { JobApplication } from "@/lib/types";
import Link from "next/link";

export default function ApplicationsPage() {
  const { data: applications, loading } = useApi<JobApplication[]>("/api/v1/jobs/applications");

  const getStatusBadge = (status: string) => {
    const statusConfig = APPLICATION_STATUSES.find((s) => s.value === status);
    return (
      <span className={`inline-flex items-center rounded-full px-2.5 py-0.5 text-xs font-medium ${statusConfig?.color || "bg-gray-100 text-gray-800"}`}>
        {statusConfig?.label || status}
      </span>
    );
  };

  if (loading) {
    return (
      <div className="space-y-6">
        <Skeleton className="h-10 w-64" />
        <Skeleton className="h-96 w-full" />
      </div>
    );
  }

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-gray-900">Applications</h1>
        <p className="text-sm text-gray-500">Track your job applications</p>
      </div>

      {/* Status summary */}
      <div className="grid grid-cols-2 gap-4 sm:grid-cols-4">
        {APPLICATION_STATUSES.slice(0, 4).map((status) => {
          const count = applications?.filter((a) => a.status === status.value).length || 0;
          return (
            <Card key={status.value}>
              <CardContent className="p-4">
                <p className="text-sm text-gray-500">{status.label}</p>
                <p className="mt-1 text-2xl font-bold text-gray-900">{count}</p>
              </CardContent>
            </Card>
          );
        })}
      </div>

      <Card>
        <CardHeader>
          <CardTitle>All Applications</CardTitle>
        </CardHeader>
        <CardContent>
          {!applications || applications.length === 0 ? (
            <p className="py-8 text-center text-sm text-gray-500">
              No applications yet. Start applying to jobs!
            </p>
          ) : (
            <Table>
              <TableHeader>
                <TableRow>
                  <TableHead>Position</TableHead>
                  <TableHead>Company</TableHead>
                  <TableHead>Status</TableHead>
                  <TableHead>Applied</TableHead>
                  <TableHead>Next Step</TableHead>
                </TableRow>
              </TableHeader>
              <TableBody>
                {applications.map((app) => (
                  <TableRow key={app.id}>
                    <TableCell>
                      <Link href={`/jobs/${app.job_id}`} className="font-medium text-primary-600 hover:text-primary-700">
                        {app.job.title}
                      </Link>
                    </TableCell>
                    <TableCell className="text-gray-500">{app.job.company}</TableCell>
                    <TableCell>{getStatusBadge(app.status)}</TableCell>
                    <TableCell className="text-gray-500">{formatDate(app.applied_at)}</TableCell>
                    <TableCell className="text-gray-500">{app.next_step || "-"}</TableCell>
                  </TableRow>
                ))}
              </TableBody>
            </Table>
          )}
        </CardContent>
      </Card>
    </div>
  );
}

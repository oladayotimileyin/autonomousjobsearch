"use client";

import Link from "next/link";
import { Plus, Calendar, BookOpen } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Skeleton } from "@/components/ui/skeleton";
import { useApi } from "@/hooks/use-api";
import { formatDate } from "@/lib/utils";
import type { InterviewPrep } from "@/lib/types";

export default function InterviewsPage() {
  const { data: preps, loading } = useApi<InterviewPrep[]>("/api/v1/interviews");

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold text-gray-900">Interview Prep</h1>
          <p className="text-sm text-gray-500">Prepare for your upcoming interviews</p>
        </div>
        <div className="flex gap-2">
          <Link href="/interviews/mock">
            <Button variant="outline">
              <BookOpen className="mr-2 h-4 w-4" />
              Mock Interview
            </Button>
          </Link>
          <Button>
            <Plus className="mr-2 h-4 w-4" />
            New Prep Session
          </Button>
        </div>
      </div>

      {loading ? (
        <div className="grid grid-cols-1 gap-4 md:grid-cols-2">
          {Array.from({ length: 4 }).map((_, i) => (
            <Skeleton key={i} className="h-40 w-full" />
          ))}
        </div>
      ) : !preps || preps.length === 0 ? (
        <div className="flex flex-col items-center justify-center py-20">
          <Calendar className="h-12 w-12 text-gray-300" />
          <h2 className="mt-4 text-lg font-semibold text-gray-900">No prep sessions</h2>
          <p className="mt-2 text-sm text-gray-500">Start preparing for your interviews.</p>
        </div>
      ) : (
        <div className="grid grid-cols-1 gap-4 md:grid-cols-2">
          {preps.map((prep) => (
            <Link key={prep.id} href={`/interviews/${prep.id}`}>
              <Card className="h-full cursor-pointer transition-shadow hover:shadow-md">
                <CardHeader>
                  <div className="flex items-start justify-between">
                    <div>
                      <CardTitle className="text-base">{prep.job_title}</CardTitle>
                      <p className="text-sm text-gray-500">{prep.company}</p>
                    </div>
                    <Badge variant="secondary">{prep.interview_type}</Badge>
                  </div>
                </CardHeader>
                <CardContent>
                  <div className="flex items-center justify-between text-sm text-gray-500">
                    <span>{prep.questions.length} questions</span>
                    {prep.scheduled_at && (
                      <span className="flex items-center gap-1">
                        <Calendar className="h-3 w-3" />
                        {formatDate(prep.scheduled_at)}
                      </span>
                    )}
                  </div>
                </CardContent>
              </Card>
            </Link>
          ))}
        </div>
      )}
    </div>
  );
}

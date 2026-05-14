"use client";

import Link from "next/link";
import { Plus, FileText } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Card, CardContent } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Skeleton } from "@/components/ui/skeleton";
import { useApi } from "@/hooks/use-api";
import { formatDate } from "@/lib/utils";
import type { CoverLetter } from "@/lib/types";

export default function CoverLettersPage() {
  const { data: letters, loading } = useApi<CoverLetter[]>("/api/v1/cover-letters");

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold text-gray-900">Cover Letters</h1>
          <p className="text-sm text-gray-500">AI-generated cover letters for your applications</p>
        </div>
        <Link href="/cover-letters/new">
          <Button>
            <Plus className="mr-2 h-4 w-4" />
            New Cover Letter
          </Button>
        </Link>
      </div>

      {loading ? (
        <div className="grid grid-cols-1 gap-4 md:grid-cols-2">
          {Array.from({ length: 4 }).map((_, i) => (
            <Skeleton key={i} className="h-40 w-full" />
          ))}
        </div>
      ) : !letters || letters.length === 0 ? (
        <div className="flex flex-col items-center justify-center py-20">
          <FileText className="h-12 w-12 text-gray-300" />
          <h2 className="mt-4 text-lg font-semibold text-gray-900">No cover letters yet</h2>
          <p className="mt-2 text-sm text-gray-500">Generate your first cover letter.</p>
          <Link href="/cover-letters/new" className="mt-4">
            <Button>Generate Cover Letter</Button>
          </Link>
        </div>
      ) : (
        <div className="grid grid-cols-1 gap-4 md:grid-cols-2">
          {letters.map((letter) => (
            <Link key={letter.id} href={`/cover-letters/${letter.id}`}>
              <Card className="h-full cursor-pointer transition-shadow hover:shadow-md">
                <CardContent className="p-6">
                  <div className="flex items-start justify-between">
                    <div>
                      <h3 className="font-semibold text-gray-900">{letter.name}</h3>
                      {letter.company && (
                        <p className="mt-1 text-sm text-gray-500">
                          {letter.job_title} at {letter.company}
                        </p>
                      )}
                    </div>
                    <Badge variant="secondary">{letter.tone}</Badge>
                  </div>
                  <p className="mt-3 text-sm text-gray-600 line-clamp-2">
                    {letter.content.slice(0, 150)}...
                  </p>
                  <p className="mt-3 text-xs text-gray-400">
                    Created {formatDate(letter.created_at)}
                  </p>
                </CardContent>
              </Card>
            </Link>
          ))}
        </div>
      )}
    </div>
  );
}

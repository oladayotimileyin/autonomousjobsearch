"use client";

import Link from "next/link";
import { MapPin, DollarSign, Bookmark, Building } from "lucide-react";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Card, CardContent } from "@/components/ui/card";
import { JobMatchScore } from "./job-match-score";
import { formatCurrency } from "@/lib/utils";
import type { Job } from "@/lib/types";

interface JobCardProps {
  job: Job;
  saved?: boolean;
}

export function JobCard({ job, saved = false }: JobCardProps) {
  return (
    <Link href={`/jobs/${job.id}`}>
      <Card className="h-full cursor-pointer transition-shadow hover:shadow-md">
        <CardContent className="p-5">
          <div className="flex items-start justify-between">
            <div className="flex items-start gap-3">
              <div className="flex h-10 w-10 items-center justify-center rounded-lg bg-gray-100">
                {job.company_logo ? (
                  <img src={job.company_logo} alt={job.company} className="h-8 w-8 rounded" />
                ) : (
                  <Building className="h-5 w-5 text-gray-400" />
                )}
              </div>
              <div>
                <h3 className="font-semibold text-gray-900">{job.title}</h3>
                <p className="text-sm text-gray-500">{job.company}</p>
              </div>
            </div>
            {job.match_score !== undefined && <JobMatchScore score={job.match_score} />}
          </div>

          <div className="mt-3 flex flex-wrap items-center gap-2 text-sm text-gray-500">
            <span className="flex items-center gap-1">
              <MapPin className="h-3.5 w-3.5" />
              {job.location}
            </span>
            {job.salary_min && (
              <span className="flex items-center gap-1">
                <DollarSign className="h-3.5 w-3.5" />
                {formatCurrency(job.salary_min)}
                {job.salary_max && ` - ${formatCurrency(job.salary_max)}`}
              </span>
            )}
          </div>

          <div className="mt-3 flex flex-wrap gap-1.5">
            <Badge variant="secondary">{job.remote_type}</Badge>
            <Badge variant="outline">{job.job_type.replace("_", " ")}</Badge>
            <Badge variant="outline">{job.experience_level}</Badge>
          </div>

          <div className="mt-3 flex items-center justify-between">
            <div className="flex flex-wrap gap-1">
              {job.skills.slice(0, 3).map((skill) => (
                <span
                  key={skill}
                  className="rounded bg-gray-100 px-2 py-0.5 text-xs text-gray-600"
                >
                  {skill}
                </span>
              ))}
              {job.skills.length > 3 && (
                <span className="text-xs text-gray-400">+{job.skills.length - 3}</span>
              )}
            </div>
            <Button
              variant="ghost"
              size="icon"
              className="h-8 w-8"
              onClick={(e) => { e.preventDefault(); }}
            >
              <Bookmark className={`h-4 w-4 ${saved ? "fill-primary-500 text-primary-500" : ""}`} />
            </Button>
          </div>
        </CardContent>
      </Card>
    </Link>
  );
}

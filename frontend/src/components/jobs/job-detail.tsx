"use client";

import { MapPin, DollarSign, Clock, Building, ExternalLink, Bookmark, FileText, BookOpen } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Badge } from "@/components/ui/badge";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Separator } from "@/components/ui/separator";
import { JobMatchScore } from "./job-match-score";
import { formatCurrency, formatDate } from "@/lib/utils";
import type { Job } from "@/lib/types";
import Link from "next/link";

interface JobDetailProps {
  job: Job;
}

export function JobDetail({ job }: JobDetailProps) {
  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex items-start justify-between">
        <div className="flex items-start gap-4">
          <div className="flex h-14 w-14 items-center justify-center rounded-lg bg-gray-100">
            {job.company_logo ? (
              <img src={job.company_logo} alt={job.company} className="h-10 w-10 rounded" />
            ) : (
              <Building className="h-7 w-7 text-gray-400" />
            )}
          </div>
          <div>
            <h1 className="text-2xl font-bold text-gray-900">{job.title}</h1>
            <p className="text-lg text-gray-600">{job.company}</p>
            <div className="mt-2 flex flex-wrap items-center gap-3 text-sm text-gray-500">
              <span className="flex items-center gap-1">
                <MapPin className="h-4 w-4" /> {job.location}
              </span>
              {job.salary_min && (
                <span className="flex items-center gap-1">
                  <DollarSign className="h-4 w-4" />
                  {formatCurrency(job.salary_min)}{job.salary_max && ` - ${formatCurrency(job.salary_max)}`}
                </span>
              )}
              <span className="flex items-center gap-1">
                <Clock className="h-4 w-4" /> Posted {formatDate(job.posted_at)}
              </span>
            </div>
          </div>
        </div>
        {job.match_score !== undefined && <JobMatchScore score={job.match_score} size="md" />}
      </div>

      <div className="flex flex-wrap gap-2">
        <Badge>{job.remote_type}</Badge>
        <Badge variant="outline">{job.job_type.replace("_", " ")}</Badge>
        <Badge variant="outline">{job.experience_level}</Badge>
      </div>

      {/* Action buttons */}
      <div className="flex flex-wrap gap-3">
        <Button size="lg">Apply Now</Button>
        <Button variant="outline" size="lg">
          <Bookmark className="mr-2 h-4 w-4" /> Save
        </Button>
        <Link href="/resumes/new">
          <Button variant="outline" size="lg">
            <FileText className="mr-2 h-4 w-4" /> Generate Resume
          </Button>
        </Link>
        <Link href="/cover-letters/new">
          <Button variant="outline" size="lg">
            <BookOpen className="mr-2 h-4 w-4" /> Generate Cover Letter
          </Button>
        </Link>
      </div>

      <Separator />

      {/* Description */}
      <Card>
        <CardHeader>
          <CardTitle>Job Description</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="prose prose-sm max-w-none text-gray-700 whitespace-pre-wrap">
            {job.description}
          </div>
        </CardContent>
      </Card>

      {/* Requirements */}
      {job.requirements.length > 0 && (
        <Card>
          <CardHeader>
            <CardTitle>Requirements</CardTitle>
          </CardHeader>
          <CardContent>
            <ul className="space-y-2">
              {job.requirements.map((req, i) => (
                <li key={i} className="flex items-start gap-2 text-sm text-gray-700">
                  <span className="mt-1 h-1.5 w-1.5 shrink-0 rounded-full bg-gray-400" />
                  {req}
                </li>
              ))}
            </ul>
          </CardContent>
        </Card>
      )}

      {/* Skills */}
      <Card>
        <CardHeader>
          <CardTitle>Required Skills</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="flex flex-wrap gap-2">
            {job.skills.map((skill) => (
              <Badge key={skill} variant="secondary">{skill}</Badge>
            ))}
          </div>
        </CardContent>
      </Card>

      {/* Benefits */}
      {job.benefits.length > 0 && (
        <Card>
          <CardHeader>
            <CardTitle>Benefits</CardTitle>
          </CardHeader>
          <CardContent>
            <ul className="grid grid-cols-1 gap-2 sm:grid-cols-2">
              {job.benefits.map((benefit, i) => (
                <li key={i} className="flex items-center gap-2 text-sm text-gray-700">
                  <span className="h-1.5 w-1.5 rounded-full bg-green-400" />
                  {benefit}
                </li>
              ))}
            </ul>
          </CardContent>
        </Card>
      )}

      {/* Source */}
      <div className="text-sm text-gray-500">
        Source: {job.source} |{" "}
        <a href={job.source_url} target="_blank" rel="noopener noreferrer" className="text-primary-600 hover:text-primary-700 inline-flex items-center gap-1">
          View Original <ExternalLink className="h-3 w-3" />
        </a>
      </div>
    </div>
  );
}

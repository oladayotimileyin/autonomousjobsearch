"use client";

import { useState } from "react";
import { useParams } from "next/navigation";
import { ChevronDown, ChevronUp, Lightbulb } from "lucide-react";
import { useApi } from "@/hooks/use-api";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Textarea } from "@/components/ui/textarea";
import { Skeleton } from "@/components/ui/skeleton";
import type { InterviewPrep, InterviewQuestion } from "@/lib/types";

function QuestionItem({ question }: { question: InterviewQuestion }) {
  const [expanded, setExpanded] = useState(false);
  const [answer, setAnswer] = useState(question.user_answer || "");

  const difficultyColor = {
    easy: "bg-green-100 text-green-800",
    medium: "bg-yellow-100 text-yellow-800",
    hard: "bg-red-100 text-red-800",
  };

  return (
    <Card>
      <CardHeader className="cursor-pointer" onClick={() => setExpanded(!expanded)}>
        <div className="flex items-start justify-between">
          <div className="flex-1">
            <p className="font-medium text-gray-900">{question.question}</p>
            <div className="mt-1 flex items-center gap-2">
              <Badge variant="secondary">{question.category}</Badge>
              <span className={`inline-flex rounded-full px-2 py-0.5 text-xs font-medium ${difficultyColor[question.difficulty]}`}>
                {question.difficulty}
              </span>
            </div>
          </div>
          {expanded ? (
            <ChevronUp className="h-5 w-5 text-gray-400" />
          ) : (
            <ChevronDown className="h-5 w-5 text-gray-400" />
          )}
        </div>
      </CardHeader>
      {expanded && (
        <CardContent className="space-y-4">
          <div className="space-y-2">
            <label className="text-sm font-medium text-gray-700">Your Answer (STAR Format)</label>
            <Textarea
              placeholder="Situation: ... Task: ... Action: ... Result: ..."
              value={answer}
              onChange={(e) => setAnswer(e.target.value)}
              rows={6}
            />
          </div>
          {question.sample_answer && (
            <div className="rounded-md bg-blue-50 p-4">
              <div className="flex items-center gap-2 text-sm font-medium text-blue-800">
                <Lightbulb className="h-4 w-4" />
                Sample Answer
              </div>
              <p className="mt-2 text-sm text-blue-700">{question.sample_answer}</p>
            </div>
          )}
        </CardContent>
      )}
    </Card>
  );
}

export default function InterviewPrepPage() {
  const params = useParams();
  const id = params.id as string;
  const { data: prep, loading } = useApi<InterviewPrep>(`/api/v1/interviews/${id}`);

  if (loading) {
    return <Skeleton className="h-[600px] w-full" />;
  }

  if (!prep) {
    return <p className="py-20 text-center text-gray-500">Prep session not found</p>;
  }

  return (
    <div className="mx-auto max-w-3xl space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-gray-900">{prep.job_title}</h1>
        <p className="text-sm text-gray-500">{prep.company} - {prep.interview_type} interview</p>
      </div>

      {prep.tips.length > 0 && (
        <Card className="border-primary-200 bg-primary-50">
          <CardHeader>
            <CardTitle className="text-base text-primary-800">Tips</CardTitle>
          </CardHeader>
          <CardContent>
            <ul className="space-y-1">
              {prep.tips.map((tip, i) => (
                <li key={i} className="text-sm text-primary-700">• {tip}</li>
              ))}
            </ul>
          </CardContent>
        </Card>
      )}

      <div className="space-y-4">
        <h2 className="text-lg font-semibold text-gray-900">
          Questions ({prep.questions.length})
        </h2>
        {prep.questions.map((q) => (
          <QuestionItem key={q.id} question={q} />
        ))}
      </div>

      <Button className="w-full">Save Progress</Button>
    </div>
  );
}

"use client";

import { useState } from "react";
import { useParams } from "next/navigation";
import { Wand2, Copy, Download } from "lucide-react";
import { useApi } from "@/hooks/use-api";
import { Button } from "@/components/ui/button";
import { Textarea } from "@/components/ui/textarea";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Skeleton } from "@/components/ui/skeleton";
import type { CoverLetter } from "@/lib/types";
import api from "@/lib/api";

export default function CoverLetterEditorPage() {
  const params = useParams();
  const id = params.id as string;
  const { data: letter, loading } = useApi<CoverLetter>(`/api/v1/cover-letters/${id}`);
  const [content, setContent] = useState("");
  const [refining, setRefining] = useState(false);

  if (loading) {
    return <Skeleton className="h-[600px] w-full" />;
  }

  if (!letter) {
    return <p className="py-20 text-center text-gray-500">Cover letter not found</p>;
  }

  const displayContent = content || letter.content;

  const handleRefine = async () => {
    setRefining(true);
    try {
      const result = await api.post<{ content: string }>(`/api/v1/cover-letters/${id}/refine`, {
        content: displayContent,
      });
      setContent(result.content);
    } catch {
      // error handled
    } finally {
      setRefining(false);
    }
  };

  const handleCopy = () => {
    navigator.clipboard.writeText(displayContent);
  };

  return (
    <div className="mx-auto max-w-4xl space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold text-gray-900">{letter.name}</h1>
          {letter.company && (
            <p className="text-sm text-gray-500">
              {letter.job_title} at {letter.company}
            </p>
          )}
        </div>
        <Badge variant="secondary">{letter.tone}</Badge>
      </div>

      <Card>
        <CardHeader>
          <div className="flex items-center justify-between">
            <CardTitle>Content</CardTitle>
            <div className="flex gap-2">
              <Button variant="outline" size="sm" onClick={handleCopy}>
                <Copy className="mr-2 h-4 w-4" />
                Copy
              </Button>
              <Button variant="outline" size="sm">
                <Download className="mr-2 h-4 w-4" />
                Download
              </Button>
              <Button size="sm" onClick={handleRefine} loading={refining}>
                <Wand2 className="mr-2 h-4 w-4" />
                Refine with AI
              </Button>
            </div>
          </div>
        </CardHeader>
        <CardContent>
          <Textarea
            value={displayContent}
            onChange={(e) => setContent(e.target.value)}
            className="min-h-[400px] font-mono text-sm"
          />
        </CardContent>
      </Card>
    </div>
  );
}

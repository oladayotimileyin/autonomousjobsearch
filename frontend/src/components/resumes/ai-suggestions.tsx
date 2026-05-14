"use client";

import { useState } from "react";
import { Wand2, RefreshCw } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import api from "@/lib/api";

interface AiSuggestionsProps {
  resumeId: string;
}

interface Suggestion {
  id: string;
  section: string;
  suggestion: string;
  applied: boolean;
}

export function AiSuggestions({ resumeId }: AiSuggestionsProps) {
  const [suggestions, setSuggestions] = useState<Suggestion[]>([]);
  const [loading, setLoading] = useState(false);

  const fetchSuggestions = async () => {
    setLoading(true);
    try {
      const result = await api.get<Suggestion[]>(`/api/v1/resumes/${resumeId}/suggestions`);
      setSuggestions(result);
    } catch {
      // Fallback suggestions for demo
      setSuggestions([
        { id: "1", section: "Summary", suggestion: "Consider adding specific metrics to quantify your impact.", applied: false },
        { id: "2", section: "Experience", suggestion: "Use action verbs like 'spearheaded' or 'implemented' to start bullet points.", applied: false },
        { id: "3", section: "Skills", suggestion: "Add relevant certifications to strengthen your technical credibility.", applied: false },
      ]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <Card>
      <CardHeader>
        <div className="flex items-center justify-between">
          <CardTitle className="flex items-center gap-2 text-base">
            <Wand2 className="h-4 w-4 text-primary-600" />
            AI Suggestions
          </CardTitle>
          <Button variant="ghost" size="sm" onClick={fetchSuggestions} loading={loading}>
            <RefreshCw className="h-4 w-4" />
          </Button>
        </div>
      </CardHeader>
      <CardContent>
        {suggestions.length === 0 ? (
          <div className="text-center py-6">
            <Wand2 className="mx-auto h-8 w-8 text-gray-300" />
            <p className="mt-2 text-sm text-gray-500">
              Click refresh to get AI suggestions for improving your resume.
            </p>
            <Button variant="outline" size="sm" className="mt-3" onClick={fetchSuggestions} loading={loading}>
              Get Suggestions
            </Button>
          </div>
        ) : (
          <div className="space-y-3">
            {suggestions.map((suggestion) => (
              <div
                key={suggestion.id}
                className={`rounded-md border p-3 ${suggestion.applied ? "border-green-200 bg-green-50" : "border-gray-200"}`}
              >
                <span className="text-xs font-medium text-primary-600">{suggestion.section}</span>
                <p className="mt-1 text-sm text-gray-700">{suggestion.suggestion}</p>
                {!suggestion.applied && (
                  <Button
                    variant="ghost"
                    size="sm"
                    className="mt-2 h-7 text-xs"
                    onClick={() =>
                      setSuggestions(suggestions.map((s) =>
                        s.id === suggestion.id ? { ...s, applied: true } : s
                      ))
                    }
                  >
                    Apply
                  </Button>
                )}
              </div>
            ))}
          </div>
        )}
      </CardContent>
    </Card>
  );
}

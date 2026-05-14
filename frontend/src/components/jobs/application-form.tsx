"use client";

import { useState } from "react";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Textarea } from "@/components/ui/textarea";
import { Select } from "@/components/ui/select";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import api from "@/lib/api";

interface ApplicationFormProps {
  jobId: string;
  onSubmit?: () => void;
}

export function ApplicationForm({ jobId, onSubmit }: ApplicationFormProps) {
  const [resumeId, setResumeId] = useState("");
  const [coverLetterId, setCoverLetterId] = useState("");
  const [notes, setNotes] = useState("");
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    try {
      await api.post(`/api/v1/jobs/${jobId}/apply`, {
        resume_id: resumeId || undefined,
        cover_letter_id: coverLetterId || undefined,
        notes: notes || undefined,
      });
      onSubmit?.();
    } catch {
      // error handled
    } finally {
      setLoading(false);
    }
  };

  return (
    <Card>
      <CardHeader>
        <CardTitle>Submit Application</CardTitle>
      </CardHeader>
      <CardContent>
        <form onSubmit={handleSubmit} className="space-y-4">
          <div className="space-y-2">
            <Label htmlFor="resume">Resume</Label>
            <Select
              options={[{ value: "default", label: "My Resume" }]}
              value={resumeId}
              onChange={setResumeId}
              placeholder="Select a resume..."
            />
          </div>

          <div className="space-y-2">
            <Label htmlFor="coverLetter">Cover Letter (optional)</Label>
            <Select
              options={[{ value: "generated", label: "AI Generated" }]}
              value={coverLetterId}
              onChange={setCoverLetterId}
              placeholder="Select or generate..."
            />
          </div>

          <div className="space-y-2">
            <Label htmlFor="notes">Additional Notes</Label>
            <Textarea
              id="notes"
              value={notes}
              onChange={(e) => setNotes(e.target.value)}
              placeholder="Any additional information..."
              rows={3}
            />
          </div>

          <Button type="submit" className="w-full" loading={loading}>
            Submit Application
          </Button>
        </form>
      </CardContent>
    </Card>
  );
}

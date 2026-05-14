"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";
import { Upload, Wand2, FileText } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { TemplateSelector } from "@/components/resumes/template-selector";
import api from "@/lib/api";

export default function NewResumePage() {
  const router = useRouter();
  const [step, setStep] = useState(1);
  const [name, setName] = useState("");
  const [templateId, setTemplateId] = useState("");
  const [method, setMethod] = useState<"scratch" | "upload" | "ai">("scratch");
  const [loading, setLoading] = useState(false);

  const handleCreate = async () => {
    if (!name) return;
    setLoading(true);
    try {
      const resume = await api.post<{ id: string }>("/api/v1/resumes", {
        name,
        template_id: templateId || "default",
        method,
      });
      router.push(`/resumes/${resume.id}`);
    } catch {
      setLoading(false);
    }
  };

  return (
    <div className="mx-auto max-w-3xl space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-gray-900">New Resume</h1>
        <p className="text-sm text-gray-500">Create a new resume in a few steps</p>
      </div>

      {step === 1 && (
        <div className="space-y-6">
          <div className="space-y-2">
            <Label htmlFor="name" required>Resume Name</Label>
            <Input
              id="name"
              placeholder="e.g., Software Engineer Resume"
              value={name}
              onChange={(e) => setName(e.target.value)}
            />
          </div>

          <div className="space-y-3">
            <Label>How would you like to start?</Label>
            <div className="grid grid-cols-1 gap-4 sm:grid-cols-3">
              <Card
                className={`cursor-pointer transition-all ${method === "scratch" ? "border-primary-500 ring-2 ring-primary-200" : ""}`}
                onClick={() => setMethod("scratch")}
              >
                <CardContent className="flex flex-col items-center p-6 text-center">
                  <FileText className="h-8 w-8 text-primary-600" />
                  <p className="mt-2 font-medium text-gray-900">Start Fresh</p>
                  <p className="mt-1 text-xs text-gray-500">Build from scratch</p>
                </CardContent>
              </Card>
              <Card
                className={`cursor-pointer transition-all ${method === "upload" ? "border-primary-500 ring-2 ring-primary-200" : ""}`}
                onClick={() => setMethod("upload")}
              >
                <CardContent className="flex flex-col items-center p-6 text-center">
                  <Upload className="h-8 w-8 text-primary-600" />
                  <p className="mt-2 font-medium text-gray-900">Upload Existing</p>
                  <p className="mt-1 text-xs text-gray-500">Import a PDF or DOCX</p>
                </CardContent>
              </Card>
              <Card
                className={`cursor-pointer transition-all ${method === "ai" ? "border-primary-500 ring-2 ring-primary-200" : ""}`}
                onClick={() => setMethod("ai")}
              >
                <CardContent className="flex flex-col items-center p-6 text-center">
                  <Wand2 className="h-8 w-8 text-primary-600" />
                  <p className="mt-2 font-medium text-gray-900">AI Generate</p>
                  <p className="mt-1 text-xs text-gray-500">Let AI build it for you</p>
                </CardContent>
              </Card>
            </div>
          </div>

          <Button onClick={() => setStep(2)} disabled={!name}>
            Next: Choose Template
          </Button>
        </div>
      )}

      {step === 2 && (
        <div className="space-y-6">
          <Card>
            <CardHeader>
              <CardTitle>Choose a Template</CardTitle>
            </CardHeader>
            <CardContent>
              <TemplateSelector selected={templateId} onSelect={setTemplateId} />
            </CardContent>
          </Card>

          <div className="flex gap-3">
            <Button variant="outline" onClick={() => setStep(1)}>
              Back
            </Button>
            <Button onClick={handleCreate} loading={loading}>
              Create Resume
            </Button>
          </div>
        </div>
      )}
    </div>
  );
}

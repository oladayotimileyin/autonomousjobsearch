"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";
import { Send, Wand2 } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Textarea } from "@/components/ui/textarea";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import api from "@/lib/api";

export default function ComposeEmailPage() {
  const router = useRouter();
  const [to, setTo] = useState("");
  const [subject, setSubject] = useState("");
  const [body, setBody] = useState("");
  const [loading, setLoading] = useState(false);
  const [aiLoading, setAiLoading] = useState(false);

  const handleSend = async () => {
    if (!to || !subject || !body) return;
    setLoading(true);
    try {
      await api.post("/api/v1/outreach/send", {
        to,
        subject,
        body,
      });
      router.push("/outreach");
    } catch {
      setLoading(false);
    }
  };

  const handleAiAssist = async () => {
    setAiLoading(true);
    try {
      const result = await api.post<{ subject: string; body: string }>("/api/v1/outreach/generate", {
        recipient: to,
        context: subject,
      });
      setSubject(result.subject);
      setBody(result.body);
    } catch {
      // error handled
    } finally {
      setAiLoading(false);
    }
  };

  return (
    <div className="mx-auto max-w-3xl space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-gray-900">Compose Email</h1>
        <p className="text-sm text-gray-500">Write and send an outreach email</p>
      </div>

      <Card>
        <CardHeader>
          <div className="flex items-center justify-between">
            <CardTitle>New Email</CardTitle>
            <Button variant="outline" size="sm" onClick={handleAiAssist} loading={aiLoading}>
              <Wand2 className="mr-2 h-4 w-4" />
              AI Assist
            </Button>
          </div>
        </CardHeader>
        <CardContent className="space-y-4">
          <div className="space-y-2">
            <Label htmlFor="to" required>To</Label>
            <Input
              id="to"
              type="email"
              placeholder="recipient@company.com"
              value={to}
              onChange={(e) => setTo(e.target.value)}
            />
          </div>

          <div className="space-y-2">
            <Label htmlFor="subject" required>Subject</Label>
            <Input
              id="subject"
              placeholder="Email subject..."
              value={subject}
              onChange={(e) => setSubject(e.target.value)}
            />
          </div>

          <div className="space-y-2">
            <Label htmlFor="body" required>Message</Label>
            <Textarea
              id="body"
              placeholder="Write your email..."
              value={body}
              onChange={(e) => setBody(e.target.value)}
              rows={12}
            />
          </div>
        </CardContent>
      </Card>

      <div className="flex justify-end gap-3">
        <Button variant="outline" onClick={() => router.back()}>
          Cancel
        </Button>
        <Button onClick={handleSend} loading={loading} disabled={!to || !subject || !body}>
          <Send className="mr-2 h-4 w-4" />
          Send Email
        </Button>
      </div>
    </div>
  );
}

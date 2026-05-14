"use client";

import { Plus, Trash2, Mail, Clock } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Textarea } from "@/components/ui/textarea";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";

interface CampaignStep {
  type: string;
  subject: string;
  template: string;
  delay_days: number;
}

interface CampaignBuilderProps {
  steps: CampaignStep[];
  onStepsChange: (steps: CampaignStep[]) => void;
}

export function CampaignBuilder({ steps, onStepsChange }: CampaignBuilderProps) {
  const addStep = () => {
    onStepsChange([...steps, { type: "email", subject: "", template: "", delay_days: 2 }]);
  };

  const removeStep = (index: number) => {
    onStepsChange(steps.filter((_, i) => i !== index));
  };

  const updateStep = (index: number, field: keyof CampaignStep, value: string | number) => {
    const updated = [...steps];
    updated[index] = { ...updated[index], [field]: value };
    onStepsChange(updated);
  };

  return (
    <Card>
      <CardHeader>
        <div className="flex items-center justify-between">
          <CardTitle>Sequence Steps</CardTitle>
          <Button variant="outline" size="sm" onClick={addStep}>
            <Plus className="mr-2 h-4 w-4" />
            Add Step
          </Button>
        </div>
      </CardHeader>
      <CardContent className="space-y-4">
        {steps.map((step, index) => (
          <div key={index} className="rounded-lg border border-gray-200 p-4 space-y-3">
            <div className="flex items-center justify-between">
              <div className="flex items-center gap-2">
                <div className="flex h-6 w-6 items-center justify-center rounded-full bg-primary-100 text-xs font-bold text-primary-700">
                  {index + 1}
                </div>
                <Mail className="h-4 w-4 text-gray-400" />
                <span className="text-sm font-medium text-gray-700">Email</span>
              </div>
              <Button
                variant="ghost"
                size="icon"
                className="h-7 w-7 text-red-500"
                onClick={() => removeStep(index)}
                disabled={steps.length <= 1}
              >
                <Trash2 className="h-3.5 w-3.5" />
              </Button>
            </div>

            <div className="space-y-2">
              <Label>Subject</Label>
              <Input
                value={step.subject}
                onChange={(e) => updateStep(index, "subject", e.target.value)}
                placeholder="Email subject line..."
              />
            </div>

            <div className="space-y-2">
              <Label>Template</Label>
              <Textarea
                value={step.template}
                onChange={(e) => updateStep(index, "template", e.target.value)}
                placeholder="Email template content. Use {{name}}, {{company}} for variables..."
                rows={4}
              />
            </div>

            {index > 0 && (
              <div className="flex items-center gap-2">
                <Clock className="h-4 w-4 text-gray-400" />
                <Label className="text-xs text-gray-500">Wait</Label>
                <Input
                  type="number"
                  min={1}
                  value={step.delay_days}
                  onChange={(e) => updateStep(index, "delay_days", parseInt(e.target.value) || 1)}
                  className="w-16 h-8 text-sm"
                />
                <span className="text-xs text-gray-500">days before sending</span>
              </div>
            )}
          </div>
        ))}
      </CardContent>
    </Card>
  );
}

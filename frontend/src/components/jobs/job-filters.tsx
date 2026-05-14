"use client";

import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Checkbox } from "@/components/ui/checkbox";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Separator } from "@/components/ui/separator";
import { JOB_TYPES, REMOTE_TYPES, EXPERIENCE_LEVELS } from "@/lib/constants";

interface JobFiltersProps {
  filters: Record<string, string[]>;
  onFiltersChange: (filters: Record<string, string[]>) => void;
}

export function JobFilters({ filters, onFiltersChange }: JobFiltersProps) {
  const toggleFilter = (category: string, value: string) => {
    const current = filters[category] || [];
    const updated = current.includes(value)
      ? current.filter((v) => v !== value)
      : [...current, value];
    onFiltersChange({ ...filters, [category]: updated });
  };

  return (
    <Card>
      <CardHeader>
        <CardTitle className="text-base">Filters</CardTitle>
      </CardHeader>
      <CardContent className="space-y-6">
        <div className="space-y-2">
          <Label>Location</Label>
          <Input placeholder="City or state..." />
        </div>

        <Separator />

        <div className="space-y-3">
          <Label className="text-sm font-medium">Remote</Label>
          {REMOTE_TYPES.map((type) => (
            <Checkbox
              key={type.value}
              label={type.label}
              checked={(filters.remote_type || []).includes(type.value)}
              onCheckedChange={() => toggleFilter("remote_type", type.value)}
            />
          ))}
        </div>

        <Separator />

        <div className="space-y-3">
          <Label className="text-sm font-medium">Job Type</Label>
          {JOB_TYPES.map((type) => (
            <Checkbox
              key={type.value}
              label={type.label}
              checked={(filters.job_type || []).includes(type.value)}
              onCheckedChange={() => toggleFilter("job_type", type.value)}
            />
          ))}
        </div>

        <Separator />

        <div className="space-y-3">
          <Label className="text-sm font-medium">Experience</Label>
          {EXPERIENCE_LEVELS.map((level) => (
            <Checkbox
              key={level.value}
              label={level.label}
              checked={(filters.experience_level || []).includes(level.value)}
              onCheckedChange={() => toggleFilter("experience_level", level.value)}
            />
          ))}
        </div>

        <Separator />

        <div className="space-y-2">
          <Label className="text-sm font-medium">Salary Range</Label>
          <div className="grid grid-cols-2 gap-2">
            <Input placeholder="Min" type="number" />
            <Input placeholder="Max" type="number" />
          </div>
        </div>
      </CardContent>
    </Card>
  );
}

"use client";

import { useState } from "react";
import { Plus, Trash2, GripVertical } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Textarea } from "@/components/ui/textarea";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Tabs, TabsList, TabsTrigger, TabsContent } from "@/components/ui/tabs";
import type { Resume } from "@/lib/types";

interface ResumeBuilderProps {
  resume: Resume;
}

export function ResumeBuilder({ resume }: ResumeBuilderProps) {
  const [content, setContent] = useState(resume.content);

  return (
    <Tabs defaultValue="personal">
      <TabsList>
        <TabsTrigger value="personal">Personal</TabsTrigger>
        <TabsTrigger value="experience">Experience</TabsTrigger>
        <TabsTrigger value="education">Education</TabsTrigger>
        <TabsTrigger value="skills">Skills</TabsTrigger>
        <TabsTrigger value="projects">Projects</TabsTrigger>
      </TabsList>

      <TabsContent value="personal">
        <Card>
          <CardHeader>
            <CardTitle>Personal Information</CardTitle>
          </CardHeader>
          <CardContent className="space-y-4">
            <div className="grid grid-cols-2 gap-4">
              <div className="space-y-2">
                <Label>Full Name</Label>
                <Input value={content.personal_info.name} onChange={(e) => setContent({ ...content, personal_info: { ...content.personal_info, name: e.target.value } })} />
              </div>
              <div className="space-y-2">
                <Label>Email</Label>
                <Input type="email" value={content.personal_info.email} onChange={(e) => setContent({ ...content, personal_info: { ...content.personal_info, email: e.target.value } })} />
              </div>
            </div>
            <div className="grid grid-cols-2 gap-4">
              <div className="space-y-2">
                <Label>Phone</Label>
                <Input value={content.personal_info.phone} onChange={(e) => setContent({ ...content, personal_info: { ...content.personal_info, phone: e.target.value } })} />
              </div>
              <div className="space-y-2">
                <Label>Location</Label>
                <Input value={content.personal_info.location} onChange={(e) => setContent({ ...content, personal_info: { ...content.personal_info, location: e.target.value } })} />
              </div>
            </div>
            <div className="space-y-2">
              <Label>Summary</Label>
              <Textarea value={content.summary} onChange={(e) => setContent({ ...content, summary: e.target.value })} rows={4} />
            </div>
          </CardContent>
        </Card>
      </TabsContent>

      <TabsContent value="experience">
        <Card>
          <CardHeader>
            <div className="flex items-center justify-between">
              <CardTitle>Work Experience</CardTitle>
              <Button variant="outline" size="sm">
                <Plus className="mr-2 h-4 w-4" />
                Add Experience
              </Button>
            </div>
          </CardHeader>
          <CardContent className="space-y-4">
            {content.experience.map((exp, i) => (
              <div key={exp.id} className="rounded-lg border border-gray-200 p-4 space-y-3">
                <div className="flex items-center justify-between">
                  <div className="flex items-center gap-2">
                    <GripVertical className="h-4 w-4 text-gray-400 cursor-grab" />
                    <span className="font-medium text-gray-900">{exp.title} at {exp.company}</span>
                  </div>
                  <Button variant="ghost" size="icon" className="h-8 w-8 text-red-500">
                    <Trash2 className="h-4 w-4" />
                  </Button>
                </div>
                <div className="grid grid-cols-2 gap-3">
                  <Input value={exp.title} placeholder="Job Title" />
                  <Input value={exp.company} placeholder="Company" />
                </div>
                <div className="grid grid-cols-3 gap-3">
                  <Input value={exp.location} placeholder="Location" />
                  <Input value={exp.start_date} placeholder="Start Date" />
                  <Input value={exp.end_date || ""} placeholder="End Date" />
                </div>
              </div>
            ))}
          </CardContent>
        </Card>
      </TabsContent>

      <TabsContent value="education">
        <Card>
          <CardHeader>
            <div className="flex items-center justify-between">
              <CardTitle>Education</CardTitle>
              <Button variant="outline" size="sm">
                <Plus className="mr-2 h-4 w-4" />
                Add Education
              </Button>
            </div>
          </CardHeader>
          <CardContent className="space-y-4">
            {content.education.map((edu) => (
              <div key={edu.id} className="rounded-lg border border-gray-200 p-4 space-y-3">
                <div className="grid grid-cols-2 gap-3">
                  <Input value={edu.institution} placeholder="Institution" />
                  <Input value={edu.degree} placeholder="Degree" />
                </div>
                <div className="grid grid-cols-2 gap-3">
                  <Input value={edu.field} placeholder="Field of Study" />
                  <Input value={edu.gpa || ""} placeholder="GPA (optional)" />
                </div>
              </div>
            ))}
          </CardContent>
        </Card>
      </TabsContent>

      <TabsContent value="skills">
        <Card>
          <CardHeader>
            <CardTitle>Skills</CardTitle>
          </CardHeader>
          <CardContent>
            <Textarea
              value={content.skills.join(", ")}
              onChange={(e) => setContent({ ...content, skills: e.target.value.split(",").map((s) => s.trim()).filter(Boolean) })}
              placeholder="Comma-separated skills..."
              rows={4}
            />
          </CardContent>
        </Card>
      </TabsContent>

      <TabsContent value="projects">
        <Card>
          <CardHeader>
            <div className="flex items-center justify-between">
              <CardTitle>Projects</CardTitle>
              <Button variant="outline" size="sm">
                <Plus className="mr-2 h-4 w-4" />
                Add Project
              </Button>
            </div>
          </CardHeader>
          <CardContent className="space-y-4">
            {content.projects.map((project) => (
              <div key={project.id} className="rounded-lg border border-gray-200 p-4 space-y-3">
                <Input value={project.name} placeholder="Project Name" />
                <Textarea value={project.description} placeholder="Description" rows={2} />
                <Input value={project.technologies.join(", ")} placeholder="Technologies (comma-separated)" />
              </div>
            ))}
          </CardContent>
        </Card>
      </TabsContent>
    </Tabs>
  );
}

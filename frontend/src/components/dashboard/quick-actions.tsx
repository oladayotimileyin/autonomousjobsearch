"use client";

import Link from "next/link";
import { Search, FileText, Users, Mail, Mic, Wand2 } from "lucide-react";
import { Card, CardContent } from "@/components/ui/card";

const actions = [
  { title: "Search Jobs", href: "/jobs", icon: Search, color: "bg-blue-50 text-blue-600" },
  { title: "New Resume", href: "/resumes/new", icon: FileText, color: "bg-green-50 text-green-600" },
  { title: "Find Leads", href: "/leads", icon: Users, color: "bg-purple-50 text-purple-600" },
  { title: "Send Email", href: "/outreach/compose", icon: Mail, color: "bg-orange-50 text-orange-600" },
  { title: "Mock Interview", href: "/interviews/mock", icon: Mic, color: "bg-pink-50 text-pink-600" },
  { title: "AI Cover Letter", href: "/cover-letters/new", icon: Wand2, color: "bg-indigo-50 text-indigo-600" },
];

export function QuickActions() {
  return (
    <div className="grid grid-cols-2 gap-3 sm:grid-cols-3 lg:grid-cols-6">
      {actions.map((action) => {
        const Icon = action.icon;
        return (
          <Link key={action.href} href={action.href}>
            <Card className="h-full cursor-pointer transition-all hover:shadow-md hover:-translate-y-0.5">
              <CardContent className="flex flex-col items-center p-4 text-center">
                <div className={`rounded-lg p-3 ${action.color}`}>
                  <Icon className="h-5 w-5" />
                </div>
                <p className="mt-2 text-xs font-medium text-gray-700">{action.title}</p>
              </CardContent>
            </Card>
          </Link>
        );
      })}
    </div>
  );
}

"use client";

import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";

const weekData = [
  { day: "Mon", applications: 3, matches: 12 },
  { day: "Tue", applications: 5, matches: 8 },
  { day: "Wed", applications: 2, matches: 15 },
  { day: "Thu", applications: 7, matches: 10 },
  { day: "Fri", applications: 4, matches: 18 },
  { day: "Sat", applications: 1, matches: 5 },
  { day: "Sun", applications: 0, matches: 3 },
];

const maxMatches = Math.max(...weekData.map((d) => d.matches));

export function Charts() {
  return (
    <Card>
      <CardHeader>
        <CardTitle>Weekly Overview</CardTitle>
      </CardHeader>
      <CardContent>
        {/* Simple SVG bar chart */}
        <div className="flex items-end justify-between gap-2 h-48">
          {weekData.map((data) => (
            <div key={data.day} className="flex flex-1 flex-col items-center gap-1">
              <div className="w-full flex flex-col items-center gap-1" style={{ height: "160px" }}>
                <div className="w-full flex flex-col justify-end h-full gap-1">
                  <div
                    className="w-full rounded-t bg-primary-200 transition-all"
                    style={{ height: `${(data.matches / maxMatches) * 100}%` }}
                  />
                  <div
                    className="w-full rounded-t bg-primary-600 transition-all"
                    style={{ height: `${(data.applications / maxMatches) * 100}%` }}
                  />
                </div>
              </div>
              <span className="text-xs text-gray-500">{data.day}</span>
            </div>
          ))}
        </div>
        <div className="mt-4 flex items-center justify-center gap-4">
          <div className="flex items-center gap-2">
            <div className="h-3 w-3 rounded bg-primary-600" />
            <span className="text-xs text-gray-500">Applications</span>
          </div>
          <div className="flex items-center gap-2">
            <div className="h-3 w-3 rounded bg-primary-200" />
            <span className="text-xs text-gray-500">Matches</span>
          </div>
        </div>
      </CardContent>
    </Card>
  );
}

import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import type { Resume } from "@/lib/types";

interface ResumePreviewProps {
  resume: Resume;
}

export function ResumePreview({ resume }: ResumePreviewProps) {
  const { content } = resume;

  return (
    <Card>
      <CardHeader>
        <CardTitle className="text-base">Preview</CardTitle>
      </CardHeader>
      <CardContent>
        <div className="rounded border border-gray-200 bg-white p-6 text-xs space-y-4 max-h-[600px] overflow-y-auto">
          {/* Header */}
          <div className="text-center border-b border-gray-200 pb-3">
            <h2 className="text-base font-bold text-gray-900">{content.personal_info.name}</h2>
            <p className="text-gray-500 mt-1">
              {content.personal_info.email} | {content.personal_info.phone} | {content.personal_info.location}
            </p>
          </div>

          {/* Summary */}
          {content.summary && (
            <div>
              <h3 className="font-bold text-gray-900 uppercase tracking-wide border-b border-gray-300 pb-1 mb-2">Summary</h3>
              <p className="text-gray-700">{content.summary}</p>
            </div>
          )}

          {/* Experience */}
          {content.experience.length > 0 && (
            <div>
              <h3 className="font-bold text-gray-900 uppercase tracking-wide border-b border-gray-300 pb-1 mb-2">Experience</h3>
              {content.experience.map((exp) => (
                <div key={exp.id} className="mb-3">
                  <div className="flex justify-between">
                    <span className="font-semibold text-gray-900">{exp.title}</span>
                    <span className="text-gray-500">{exp.start_date} - {exp.current ? "Present" : exp.end_date}</span>
                  </div>
                  <p className="text-gray-600">{exp.company}, {exp.location}</p>
                  <ul className="mt-1 space-y-0.5 list-disc list-inside text-gray-700">
                    {exp.bullets.map((bullet, i) => (
                      <li key={i}>{bullet}</li>
                    ))}
                  </ul>
                </div>
              ))}
            </div>
          )}

          {/* Education */}
          {content.education.length > 0 && (
            <div>
              <h3 className="font-bold text-gray-900 uppercase tracking-wide border-b border-gray-300 pb-1 mb-2">Education</h3>
              {content.education.map((edu) => (
                <div key={edu.id} className="mb-2">
                  <div className="flex justify-between">
                    <span className="font-semibold text-gray-900">{edu.degree} in {edu.field}</span>
                    <span className="text-gray-500">{edu.start_date} - {edu.end_date}</span>
                  </div>
                  <p className="text-gray-600">{edu.institution}</p>
                </div>
              ))}
            </div>
          )}

          {/* Skills */}
          {content.skills.length > 0 && (
            <div>
              <h3 className="font-bold text-gray-900 uppercase tracking-wide border-b border-gray-300 pb-1 mb-2">Skills</h3>
              <p className="text-gray-700">{content.skills.join(" | ")}</p>
            </div>
          )}
        </div>
      </CardContent>
    </Card>
  );
}

import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";

interface EmailPreviewProps {
  subject: string;
  body: string;
  variables?: string[];
}

export function EmailPreview({ subject, body, variables = [] }: EmailPreviewProps) {
  const highlightVariables = (text: string) => {
    let highlighted = text;
    variables.forEach((v) => {
      highlighted = highlighted.replace(
        new RegExp(`\\{\\{${v}\\}\\}`, "g"),
        `<span class="rounded bg-primary-100 px-1 text-primary-700 font-medium">{{${v}}}</span>`
      );
    });
    return highlighted;
  };

  return (
    <Card>
      <CardHeader>
        <CardTitle className="text-base">Email Preview</CardTitle>
      </CardHeader>
      <CardContent className="space-y-4">
        <div>
          <p className="text-xs font-medium text-gray-500">Subject</p>
          <p
            className="mt-1 text-sm font-medium text-gray-900"
            dangerouslySetInnerHTML={{ __html: highlightVariables(subject) }}
          />
        </div>
        <div>
          <p className="text-xs font-medium text-gray-500">Body</p>
          <div
            className="mt-1 rounded-md border border-gray-200 p-4 text-sm text-gray-700 whitespace-pre-wrap"
            dangerouslySetInnerHTML={{ __html: highlightVariables(body) }}
          />
        </div>
        {variables.length > 0 && (
          <div>
            <p className="text-xs font-medium text-gray-500">Variables</p>
            <div className="mt-1 flex flex-wrap gap-1">
              {variables.map((v) => (
                <Badge key={v} variant="outline">{`{{${v}}}`}</Badge>
              ))}
            </div>
          </div>
        )}
      </CardContent>
    </Card>
  );
}

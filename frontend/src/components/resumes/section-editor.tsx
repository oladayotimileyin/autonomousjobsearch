"use client";

import { GripVertical, Trash2, Plus } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Textarea } from "@/components/ui/textarea";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";

interface SectionItem {
  id: string;
  [key: string]: string;
}

interface SectionEditorProps {
  title: string;
  items: SectionItem[];
  fields: { key: string; label: string; type?: "text" | "textarea" }[];
  onAdd: () => void;
  onRemove: (id: string) => void;
  onChange: (id: string, key: string, value: string) => void;
}

export function SectionEditor({ title, items, fields, onAdd, onRemove, onChange }: SectionEditorProps) {
  return (
    <Card>
      <CardHeader>
        <div className="flex items-center justify-between">
          <CardTitle className="text-base">{title}</CardTitle>
          <Button variant="outline" size="sm" onClick={onAdd}>
            <Plus className="mr-2 h-4 w-4" />
            Add
          </Button>
        </div>
      </CardHeader>
      <CardContent className="space-y-4">
        {items.length === 0 ? (
          <p className="text-sm text-gray-500 text-center py-4">
            No items yet. Click Add to create one.
          </p>
        ) : (
          items.map((item) => (
            <div key={item.id} className="rounded-lg border border-gray-200 p-4">
              <div className="flex items-center justify-between mb-3">
                <GripVertical className="h-4 w-4 text-gray-400 cursor-grab" />
                <Button
                  variant="ghost"
                  size="icon"
                  className="h-7 w-7 text-red-500"
                  onClick={() => onRemove(item.id)}
                >
                  <Trash2 className="h-3.5 w-3.5" />
                </Button>
              </div>
              <div className="space-y-3">
                {fields.map((field) =>
                  field.type === "textarea" ? (
                    <Textarea
                      key={field.key}
                      placeholder={field.label}
                      value={item[field.key] || ""}
                      onChange={(e) => onChange(item.id, field.key, e.target.value)}
                      rows={2}
                    />
                  ) : (
                    <Input
                      key={field.key}
                      placeholder={field.label}
                      value={item[field.key] || ""}
                      onChange={(e) => onChange(item.id, field.key, e.target.value)}
                    />
                  )
                )}
              </div>
            </div>
          ))
        )}
      </CardContent>
    </Card>
  );
}

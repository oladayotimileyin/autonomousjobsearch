"use client";

import * as React from "react";
import { Check } from "lucide-react";
import { cn } from "@/lib/utils";

export interface CheckboxProps extends Omit<React.ButtonHTMLAttributes<HTMLButtonElement>, "onChange"> {
  checked?: boolean;
  onCheckedChange?: (checked: boolean) => void;
  label?: string;
}

const Checkbox = React.forwardRef<HTMLButtonElement, CheckboxProps>(
  ({ className, checked = false, onCheckedChange, label, ...props }, ref) => {
    return (
      <div className="flex items-center gap-2">
        <button
          ref={ref}
          role="checkbox"
          aria-checked={checked}
          className={cn(
            "h-4 w-4 shrink-0 rounded border border-gray-300 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-primary-500 disabled:cursor-not-allowed disabled:opacity-50",
            checked && "bg-primary-600 border-primary-600",
            className
          )}
          onClick={() => onCheckedChange?.(!checked)}
          {...props}
        >
          {checked && <Check className="h-3 w-3 text-white mx-auto" />}
        </button>
        {label && (
          <span className="text-sm text-gray-700 cursor-pointer" onClick={() => onCheckedChange?.(!checked)}>
            {label}
          </span>
        )}
      </div>
    );
  }
);
Checkbox.displayName = "Checkbox";

export { Checkbox };

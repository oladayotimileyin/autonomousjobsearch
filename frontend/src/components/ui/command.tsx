"use client";

import * as React from "react";
import { Search } from "lucide-react";
import { cn } from "@/lib/utils";

interface CommandProps extends React.HTMLAttributes<HTMLDivElement> {
  children: React.ReactNode;
}

function Command({ className, children, ...props }: CommandProps) {
  return (
    <div
      className={cn(
        "flex h-full w-full flex-col overflow-hidden rounded-md bg-white",
        className
      )}
      {...props}
    >
      {children}
    </div>
  );
}

interface CommandInputProps extends React.InputHTMLAttributes<HTMLInputElement> {
  onValueChange?: (value: string) => void;
}

function CommandInput({ className, onValueChange, ...props }: CommandInputProps) {
  return (
    <div className="flex items-center border-b border-gray-200 px-3">
      <Search className="mr-2 h-4 w-4 shrink-0 opacity-50" />
      <input
        className={cn(
          "flex h-11 w-full rounded-md bg-transparent py-3 text-sm outline-none placeholder:text-gray-400",
          className
        )}
        onChange={(e) => onValueChange?.(e.target.value)}
        {...props}
      />
    </div>
  );
}

function CommandList({ className, children, ...props }: React.HTMLAttributes<HTMLDivElement>) {
  return (
    <div
      className={cn("max-h-[300px] overflow-y-auto overflow-x-hidden", className)}
      {...props}
    >
      {children}
    </div>
  );
}

function CommandEmpty({ children, className }: { children: React.ReactNode; className?: string }) {
  return <div className={cn("py-6 text-center text-sm text-gray-500", className)}>{children}</div>;
}

function CommandGroup({ heading, children, className }: { heading?: string; children: React.ReactNode; className?: string }) {
  return (
    <div className={cn("overflow-hidden p-1", className)}>
      {heading && (
        <div className="px-2 py-1.5 text-xs font-medium text-gray-500">{heading}</div>
      )}
      {children}
    </div>
  );
}

interface CommandItemProps extends React.HTMLAttributes<HTMLDivElement> {
  onSelect?: () => void;
  disabled?: boolean;
}

function CommandItem({ className, onSelect, disabled, children, ...props }: CommandItemProps) {
  return (
    <div
      className={cn(
        "relative flex cursor-pointer select-none items-center rounded-sm px-2 py-1.5 text-sm outline-none hover:bg-gray-100",
        disabled && "pointer-events-none opacity-50",
        className
      )}
      onClick={onSelect}
      {...props}
    >
      {children}
    </div>
  );
}

export { Command, CommandInput, CommandList, CommandEmpty, CommandGroup, CommandItem };

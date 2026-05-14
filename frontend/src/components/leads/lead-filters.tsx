"use client";

import { Filter } from "lucide-react";
import { Button } from "@/components/ui/button";
import {
  DropdownMenu,
  DropdownMenuTrigger,
  DropdownMenuContent,
  DropdownMenuItem,
  DropdownMenuLabel,
  DropdownMenuSeparator,
} from "@/components/ui/dropdown-menu";

export function LeadFilters() {
  return (
    <DropdownMenu>
      <DropdownMenuTrigger>
        <Button variant="outline" size="sm">
          <Filter className="mr-2 h-4 w-4" />
          Filters
        </Button>
      </DropdownMenuTrigger>
      <DropdownMenuContent align="start" className="w-48">
        <DropdownMenuLabel>Status</DropdownMenuLabel>
        <DropdownMenuItem>New</DropdownMenuItem>
        <DropdownMenuItem>Contacted</DropdownMenuItem>
        <DropdownMenuItem>Responded</DropdownMenuItem>
        <DropdownMenuItem>Qualified</DropdownMenuItem>
        <DropdownMenuSeparator />
        <DropdownMenuLabel>Score</DropdownMenuLabel>
        <DropdownMenuItem>High (80+)</DropdownMenuItem>
        <DropdownMenuItem>Medium (50-79)</DropdownMenuItem>
        <DropdownMenuItem>Low (below 50)</DropdownMenuItem>
        <DropdownMenuSeparator />
        <DropdownMenuLabel>Industry</DropdownMenuLabel>
        <DropdownMenuItem>Technology</DropdownMenuItem>
        <DropdownMenuItem>Finance</DropdownMenuItem>
        <DropdownMenuItem>Healthcare</DropdownMenuItem>
      </DropdownMenuContent>
    </DropdownMenu>
  );
}

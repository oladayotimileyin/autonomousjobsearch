"use client";

import { useState } from "react";
import { CheckCircle, XCircle, ExternalLink } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Card, CardContent, CardHeader, CardTitle, CardDescription } from "@/components/ui/card";

interface Integration {
  id: string;
  name: string;
  description: string;
  connected: boolean;
  icon: string;
}

const integrations: Integration[] = [
  { id: "linkedin", name: "LinkedIn", description: "Import profile and connections", connected: false, icon: "LI" },
  { id: "gmail", name: "Gmail", description: "Send emails directly from the platform", connected: false, icon: "GM" },
  { id: "outlook", name: "Outlook", description: "Connect your Microsoft email", connected: false, icon: "OL" },
  { id: "github", name: "GitHub", description: "Showcase your repositories", connected: true, icon: "GH" },
  { id: "apollo", name: "Apollo.io", description: "Lead enrichment and discovery", connected: false, icon: "AP" },
  { id: "sendgrid", name: "SendGrid", description: "Email delivery service", connected: false, icon: "SG" },
];

export default function IntegrationsPage() {
  const [apiKeys, setApiKeys] = useState<Record<string, string>>({});

  const handleConnect = (id: string) => {
    // Would trigger OAuth flow or API key validation
  };

  return (
    <div className="mx-auto max-w-2xl space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-gray-900">Integrations</h1>
        <p className="text-sm text-gray-500">Connect your accounts and services</p>
      </div>

      <div className="space-y-4">
        {integrations.map((integration) => (
          <Card key={integration.id}>
            <CardContent className="flex items-center justify-between p-6">
              <div className="flex items-center gap-4">
                <div className="flex h-10 w-10 items-center justify-center rounded-lg bg-gray-100 text-sm font-bold text-gray-600">
                  {integration.icon}
                </div>
                <div>
                  <h3 className="font-medium text-gray-900">{integration.name}</h3>
                  <p className="text-sm text-gray-500">{integration.description}</p>
                </div>
              </div>
              <div className="flex items-center gap-2">
                {integration.connected ? (
                  <>
                    <CheckCircle className="h-5 w-5 text-green-500" />
                    <Button variant="outline" size="sm">
                      Disconnect
                    </Button>
                  </>
                ) : (
                  <Button size="sm" onClick={() => handleConnect(integration.id)}>
                    <ExternalLink className="mr-2 h-4 w-4" />
                    Connect
                  </Button>
                )}
              </div>
            </CardContent>
          </Card>
        ))}
      </div>

      <Card>
        <CardHeader>
          <CardTitle>API Keys</CardTitle>
          <CardDescription>Add custom API keys for enhanced features</CardDescription>
        </CardHeader>
        <CardContent className="space-y-4">
          <div className="space-y-2">
            <Label htmlFor="openai-key">OpenAI API Key</Label>
            <Input
              id="openai-key"
              type="password"
              value={apiKeys.openai || ""}
              onChange={(e) => setApiKeys({ ...apiKeys, openai: e.target.value })}
              placeholder="sk-..."
            />
          </div>
          <div className="space-y-2">
            <Label htmlFor="serpapi-key">SerpAPI Key</Label>
            <Input
              id="serpapi-key"
              type="password"
              value={apiKeys.serpapi || ""}
              onChange={(e) => setApiKeys({ ...apiKeys, serpapi: e.target.value })}
              placeholder="Your SerpAPI key"
            />
          </div>
          <Button>Save API Keys</Button>
        </CardContent>
      </Card>
    </div>
  );
}

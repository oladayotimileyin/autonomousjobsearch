"use client";

import { useState } from "react";
import { Play, Pause, SkipForward, Mic, MicOff } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Progress } from "@/components/ui/progress";
import { Textarea } from "@/components/ui/textarea";

const sampleQuestions = [
  "Tell me about yourself and your background.",
  "What is your greatest professional achievement?",
  "Describe a challenging situation and how you handled it.",
  "Why are you interested in this role?",
  "Where do you see yourself in 5 years?",
];

export default function MockInterviewPage() {
  const [currentQuestion, setCurrentQuestion] = useState(0);
  const [isRecording, setIsRecording] = useState(false);
  const [answer, setAnswer] = useState("");
  const [timer, setTimer] = useState(0);
  const [started, setStarted] = useState(false);

  const progress = ((currentQuestion + 1) / sampleQuestions.length) * 100;

  const handleStart = () => {
    setStarted(true);
    setCurrentQuestion(0);
    setTimer(0);
  };

  const handleNext = () => {
    if (currentQuestion < sampleQuestions.length - 1) {
      setCurrentQuestion((prev) => prev + 1);
      setAnswer("");
      setIsRecording(false);
    }
  };

  if (!started) {
    return (
      <div className="mx-auto max-w-2xl">
        <div className="text-center py-20">
          <Mic className="mx-auto h-16 w-16 text-primary-600" />
          <h1 className="mt-6 text-2xl font-bold text-gray-900">Mock Interview</h1>
          <p className="mt-2 text-gray-500">
            Practice answering common interview questions with real-time feedback.
          </p>
          <div className="mt-6 space-y-3 text-left max-w-sm mx-auto">
            <p className="text-sm text-gray-600">
              • {sampleQuestions.length} questions to practice
            </p>
            <p className="text-sm text-gray-600">• Write or record your answers</p>
            <p className="text-sm text-gray-600">• Get AI feedback on your responses</p>
          </div>
          <Button onClick={handleStart} size="lg" className="mt-8">
            <Play className="mr-2 h-5 w-5" />
            Start Mock Interview
          </Button>
        </div>
      </div>
    );
  }

  return (
    <div className="mx-auto max-w-2xl space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-gray-900">Mock Interview</h1>
        <div className="mt-2 flex items-center gap-4">
          <Progress value={progress} className="flex-1" />
          <span className="text-sm text-gray-500">
            {currentQuestion + 1}/{sampleQuestions.length}
          </span>
        </div>
      </div>

      <Card>
        <CardHeader>
          <CardTitle className="text-base text-gray-500">Question {currentQuestion + 1}</CardTitle>
        </CardHeader>
        <CardContent>
          <p className="text-xl font-medium text-gray-900">
            {sampleQuestions[currentQuestion]}
          </p>
        </CardContent>
      </Card>

      <Card>
        <CardHeader>
          <div className="flex items-center justify-between">
            <CardTitle className="text-base">Your Answer</CardTitle>
            <div className="flex items-center gap-2">
              <span className="text-sm text-gray-500">{timer}s</span>
              <Button
                variant={isRecording ? "destructive" : "outline"}
                size="sm"
                onClick={() => setIsRecording(!isRecording)}
              >
                {isRecording ? (
                  <><MicOff className="mr-1 h-4 w-4" /> Stop</>
                ) : (
                  <><Mic className="mr-1 h-4 w-4" /> Record</>
                )}
              </Button>
            </div>
          </div>
        </CardHeader>
        <CardContent>
          <Textarea
            placeholder="Type your answer here or use the record button..."
            value={answer}
            onChange={(e) => setAnswer(e.target.value)}
            rows={6}
          />
        </CardContent>
      </Card>

      <div className="flex justify-between">
        <Button variant="outline" onClick={handleStart}>
          <Pause className="mr-2 h-4 w-4" />
          Restart
        </Button>
        <Button onClick={handleNext} disabled={currentQuestion >= sampleQuestions.length - 1}>
          <SkipForward className="mr-2 h-4 w-4" />
          Next Question
        </Button>
      </div>
    </div>
  );
}

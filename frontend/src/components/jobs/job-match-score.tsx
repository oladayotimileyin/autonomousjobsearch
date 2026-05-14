interface JobMatchScoreProps {
  score: number;
  size?: "sm" | "md";
}

export function JobMatchScore({ score, size = "sm" }: JobMatchScoreProps) {
  const radius = size === "sm" ? 16 : 24;
  const strokeWidth = size === "sm" ? 3 : 4;
  const circumference = 2 * Math.PI * radius;
  const offset = circumference - (score / 100) * circumference;
  const viewSize = (radius + strokeWidth) * 2;

  const getColor = (score: number) => {
    if (score >= 80) return "text-green-500";
    if (score >= 60) return "text-yellow-500";
    return "text-red-500";
  };

  return (
    <div className="relative inline-flex items-center justify-center">
      <svg width={viewSize} height={viewSize} className="-rotate-90">
        <circle
          cx={radius + strokeWidth}
          cy={radius + strokeWidth}
          r={radius}
          fill="none"
          stroke="currentColor"
          strokeWidth={strokeWidth}
          className="text-gray-200"
        />
        <circle
          cx={radius + strokeWidth}
          cy={radius + strokeWidth}
          r={radius}
          fill="none"
          stroke="currentColor"
          strokeWidth={strokeWidth}
          strokeDasharray={circumference}
          strokeDashoffset={offset}
          strokeLinecap="round"
          className={getColor(score)}
        />
      </svg>
      <span className={`absolute text-xs font-bold ${getColor(score)}`}>
        {score}%
      </span>
    </div>
  );
}

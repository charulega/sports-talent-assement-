class AssessmentResult {
  final double score;
  final Map<String, dynamic> metrics;
  final String? feedback;
  final double? percentile;

  AssessmentResult({
    required this.score,
    required this.metrics,
    this.feedback,
    this.percentile,
  });

  factory AssessmentResult.fromJson(Map<String, dynamic> json) {
    return AssessmentResult(
      score: (json['score'] as num).toDouble(),
      metrics: Map<String, dynamic>.from(json['metrics'] ?? {}),
      feedback: json['feedback'],
      percentile: json['percentile'] != null
          ? (json['percentile'] as num).toDouble()
          : null,
    );
  }
}

class Assessment {
  final int id;
  final String assessmentType;
  final String status; // processing | completed | failed
  final String? errorMessage;
  final DateTime createdAt;
  final AssessmentResult? result;

  Assessment({
    required this.id,
    required this.assessmentType,
    required this.status,
    this.errorMessage,
    required this.createdAt,
    this.result,
  });

  factory Assessment.fromJson(Map<String, dynamic> json) {
    return Assessment(
      id: json['id'],
      assessmentType: json['assessment_type'],
      status: json['status'],
      errorMessage: json['error_message'],
      createdAt: DateTime.parse(json['created_at']),
      result: json['result'] != null
          ? AssessmentResult.fromJson(json['result'])
          : null,
    );
  }
}

class LeaderboardEntry {
  final String name;
  final String? sport;
  final double score;
  final DateTime date;

  LeaderboardEntry({
    required this.name,
    this.sport,
    required this.score,
    required this.date,
  });

  factory LeaderboardEntry.fromJson(Map<String, dynamic> json) {
    return LeaderboardEntry(
      name: json['name'],
      sport: json['sport'],
      score: (json['score'] as num).toDouble(),
      date: DateTime.parse(json['date']),
    );
  }
}

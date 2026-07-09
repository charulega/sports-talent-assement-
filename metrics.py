import 'package:flutter/material.dart';

import '../models/assessment.dart';
import '../utils/app_config.dart';

class ResultScreen extends StatelessWidget {
  final Assessment assessment;
  const ResultScreen({super.key, required this.assessment});

  Color _scoreColor(double score) {
    if (score >= 75) return const Color(0xFF1B998B);
    if (score >= 50) return Colors.orange;
    return Colors.redAccent;
  }

  String _formatMetricKey(String key) {
    return key.replaceAll('_', ' ').replaceAllMapped(
        RegExp(r'\b\w'), (m) => m.group(0)!.toUpperCase());
  }

  @override
  Widget build(BuildContext context) {
    final result = assessment.result;

    return Scaffold(
      appBar: AppBar(title: Text("${AssessmentType.label(assessment.assessmentType)} Result")),
      body: SafeArea(
        child: assessment.status == "failed"
            ? _FailedView(message: assessment.errorMessage ?? "Analysis failed.")
            : result == null
                ? const Center(child: CircularProgressIndicator())
                : ListView(
                    padding: const EdgeInsets.all(20),
                    children: [
                      Center(
                        child: Column(
                          children: [
                            Stack(
                              alignment: Alignment.center,
                              children: [
                                SizedBox(
                                  height: 140,
                                  width: 140,
                                  child: CircularProgressIndicator(
                                    value: result.score / 100,
                                    strokeWidth: 10,
                                    backgroundColor: Colors.black12,
                                    color: _scoreColor(result.score),
                                  ),
                                ),
                                Column(
                                  mainAxisSize: MainAxisSize.min,
                                  children: [
                                    Text(
                                      result.score.toStringAsFixed(0),
                                      style: const TextStyle(fontSize: 32, fontWeight: FontWeight.bold),
                                    ),
                                    const Text("/ 100", style: TextStyle(color: Colors.black54)),
                                  ],
                                ),
                              ],
                            ),
                            if (result.percentile != null) ...[
                              const SizedBox(height: 12),
                              Text(
                                "Better than ${result.percentile!.toStringAsFixed(0)}% of athletes in this category",
                                style: const TextStyle(color: Colors.black54),
                                textAlign: TextAlign.center,
                              ),
                            ],
                          ],
                        ),
                      ),
                      const SizedBox(height: 28),
                      if (result.feedback != null) ...[
                        const Text("Coaching Feedback", style: TextStyle(fontWeight: FontWeight.bold, fontSize: 16)),
                        const SizedBox(height: 8),
                        Container(
                          padding: const EdgeInsets.all(14),
                          decoration: BoxDecoration(
                            color: Colors.white,
                            borderRadius: BorderRadius.circular(12),
                          ),
                          child: Text(result.feedback!),
                        ),
                        const SizedBox(height: 24),
                      ],
                      const Text("Detailed Metrics", style: TextStyle(fontWeight: FontWeight.bold, fontSize: 16)),
                      const SizedBox(height: 8),
                      Container(
                        decoration: BoxDecoration(
                          color: Colors.white,
                          borderRadius: BorderRadius.circular(12),
                        ),
                        child: Column(
                          children: result.metrics.entries
                              .where((e) => e.key != "note" && e.key != "method")
                              .map((e) => ListTile(
                                    dense: true,
                                    title: Text(_formatMetricKey(e.key)),
                                    trailing: Text(
                                      "${e.value}",
                                      style: const TextStyle(fontWeight: FontWeight.w600),
                                    ),
                                  ))
                              .toList(),
                        ),
                      ),
                      if (result.metrics["note"] != null) ...[
                        const SizedBox(height: 8),
                        Text(
                          result.metrics["note"],
                          style: const TextStyle(fontSize: 12, color: Colors.black45, fontStyle: FontStyle.italic),
                        ),
                      ],
                      const SizedBox(height: 24),
                      SizedBox(
                        width: double.infinity,
                        child: OutlinedButton(
                          onPressed: () => Navigator.of(context).popUntil((r) => r.isFirst),
                          child: const Text("Back to Dashboard"),
                        ),
                      ),
                    ],
                  ),
      ),
    );
  }
}

class _FailedView extends StatelessWidget {
  final String message;
  const _FailedView({required this.message});

  @override
  Widget build(BuildContext context) {
    return Center(
      child: Padding(
        padding: const EdgeInsets.all(24),
        child: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            const Icon(Icons.error_outline, color: Colors.redAccent, size: 56),
            const SizedBox(height: 12),
            Text(message, textAlign: TextAlign.center),
            const SizedBox(height: 20),
            ElevatedButton(
              onPressed: () => Navigator.of(context).pop(),
              child: const Text("Try Again"),
            ),
          ],
        ),
      ),
    );
  }
}

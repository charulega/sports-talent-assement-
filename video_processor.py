import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import 'package:intl/intl.dart';

import '../providers/auth_provider.dart';
import '../models/assessment.dart';
import '../utils/app_config.dart';
import 'result_screen.dart';

class HistoryScreen extends StatefulWidget {
  const HistoryScreen({super.key});

  @override
  State<HistoryScreen> createState() => _HistoryScreenState();
}

class _HistoryScreenState extends State<HistoryScreen> {
  late Future<List<Assessment>> _future;

  @override
  void initState() {
    super.initState();
    _load();
  }

  void _load() {
    _future = context.read<AuthProvider>().api.listAssessments();
  }

  Color _statusColor(String status) {
    switch (status) {
      case "completed":
        return Colors.green;
      case "failed":
        return Colors.red;
      default:
        return Colors.orange;
    }
  }

  @override
  Widget build(BuildContext context) {
    return RefreshIndicator(
      onRefresh: () async => setState(_load),
      child: FutureBuilder<List<Assessment>>(
        future: _future,
        builder: (context, snapshot) {
          if (snapshot.connectionState == ConnectionState.waiting) {
            return const Center(child: CircularProgressIndicator());
          }
          if (snapshot.hasError) {
            return Center(child: Text("Failed to load history: ${snapshot.error}"));
          }
          final assessments = snapshot.data ?? [];
          if (assessments.isEmpty) {
            return const Center(child: Text("No assessments yet. Go complete one!"));
          }
          return ListView.builder(
            padding: const EdgeInsets.all(16),
            itemCount: assessments.length,
            itemBuilder: (context, i) {
              final a = assessments[i];
              return Card(
                margin: const EdgeInsets.only(bottom: 10),
                elevation: 0,
                color: Colors.white,
                shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(14)),
                child: ListTile(
                  title: Text(AssessmentType.label(a.assessmentType)),
                  subtitle: Text(DateFormat('MMM d, y - h:mm a').format(a.createdAt)),
                  trailing: a.status == "completed" && a.result != null
                      ? Text(
                          a.result!.score.toStringAsFixed(0),
                          style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 18),
                        )
                      : Chip(
                          label: Text(a.status),
                          backgroundColor: _statusColor(a.status).withOpacity(0.12),
                          labelStyle: TextStyle(color: _statusColor(a.status)),
                        ),
                  onTap: a.status == "completed"
                      ? () => Navigator.of(context).push(
                            MaterialPageRoute(builder: (_) => ResultScreen(assessment: a)),
                          )
                      : null,
                ),
              );
            },
          );
        },
      ),
    );
  }
}

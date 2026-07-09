import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import '../providers/auth_provider.dart';
import '../models/assessment.dart';
import '../utils/app_config.dart';

class LeaderboardScreen extends StatefulWidget {
  const LeaderboardScreen({super.key});

  @override
  State<LeaderboardScreen> createState() => _LeaderboardScreenState();
}

class _LeaderboardScreenState extends State<LeaderboardScreen> {
  String _type = AssessmentType.verticalJump;
  late Future<List<LeaderboardEntry>> _future;

  @override
  void initState() {
    super.initState();
    _load();
  }

  void _load() {
    _future = context.read<AuthProvider>().api.getLeaderboard(_type);
  }

  @override
  Widget build(BuildContext context) {
    return Column(
      children: [
        Padding(
          padding: const EdgeInsets.all(16),
          child: SegmentedButton<String>(
            segments: AssessmentType.all
                .map((t) => ButtonSegment(value: t, label: Text(AssessmentType.label(t))))
                .toList(),
            selected: {_type},
            onSelectionChanged: (s) => setState(() {
              _type = s.first;
              _load();
            }),
          ),
        ),
        Expanded(
          child: FutureBuilder<List<LeaderboardEntry>>(
            future: _future,
            builder: (context, snapshot) {
              if (snapshot.connectionState == ConnectionState.waiting) {
                return const Center(child: CircularProgressIndicator());
              }
              if (snapshot.hasError) {
                return Center(child: Text("Failed to load leaderboard: ${snapshot.error}"));
              }
              final entries = snapshot.data ?? [];
              if (entries.isEmpty) {
                return const Center(child: Text("No scores yet for this category."));
              }
              return ListView.builder(
                padding: const EdgeInsets.symmetric(horizontal: 16),
                itemCount: entries.length,
                itemBuilder: (context, i) {
                  final e = entries[i];
                  return ListTile(
                    leading: CircleAvatar(
                      backgroundColor: i < 3 ? Colors.amber.withOpacity(0.25) : Colors.black12,
                      child: Text("${i + 1}", style: const TextStyle(fontWeight: FontWeight.bold)),
                    ),
                    title: Text(e.name),
                    subtitle: e.sport != null ? Text(e.sport!) : null,
                    trailing: Text(
                      e.score.toStringAsFixed(0),
                      style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 16),
                    ),
                  );
                },
              );
            },
          ),
        ),
      ],
    );
  }
}

import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import '../providers/auth_provider.dart';
import '../utils/app_config.dart';
import 'record_screen.dart';
import 'history_screen.dart';
import 'leaderboard_screen.dart';

class HomeScreen extends StatefulWidget {
  const HomeScreen({super.key});

  @override
  State<HomeScreen> createState() => _HomeScreenState();
}

class _HomeScreenState extends State<HomeScreen> {
  int _navIndex = 0;

  @override
  Widget build(BuildContext context) {
    final pages = [
      const _DashboardTab(),
      const HistoryScreen(),
      const LeaderboardScreen(),
    ];

    return Scaffold(
      body: SafeArea(child: pages[_navIndex]),
      bottomNavigationBar: NavigationBar(
        selectedIndex: _navIndex,
        onDestinationSelected: (i) => setState(() => _navIndex = i),
        destinations: const [
          NavigationDestination(icon: Icon(Icons.home_outlined), selectedIcon: Icon(Icons.home), label: "Home"),
          NavigationDestination(icon: Icon(Icons.history_outlined), selectedIcon: Icon(Icons.history), label: "History"),
          NavigationDestination(icon: Icon(Icons.leaderboard_outlined), selectedIcon: Icon(Icons.leaderboard), label: "Leaderboard"),
        ],
      ),
    );
  }
}

class _DashboardTab extends StatelessWidget {
  const _DashboardTab();

  @override
  Widget build(BuildContext context) {
    final auth = context.watch<AuthProvider>();
    final user = auth.user;

    return ListView(
      padding: const EdgeInsets.all(20),
      children: [
        Row(
          mainAxisAlignment: MainAxisAlignment.spaceBetween,
          children: [
            Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  "Hi, ${user?.name.split(' ').first ?? 'Athlete'} 👋",
                  style: const TextStyle(fontSize: 22, fontWeight: FontWeight.bold),
                ),
                const Text("Ready for your next assessment?", style: TextStyle(color: Colors.black54)),
              ],
            ),
            IconButton(
              icon: const Icon(Icons.logout),
              onPressed: () => auth.logout(),
              tooltip: "Log out",
            ),
          ],
        ),
        const SizedBox(height: 24),
        const Text("Choose an assessment", style: TextStyle(fontSize: 16, fontWeight: FontWeight.w600)),
        const SizedBox(height: 12),
        ...AssessmentType.all.map((type) => _AssessmentTile(type: type)),
      ],
    );
  }
}

class _AssessmentTile extends StatelessWidget {
  final String type;
  const _AssessmentTile({required this.type});

  IconData get _icon {
    switch (type) {
      case AssessmentType.verticalJump:
        return Icons.arrow_upward_rounded;
      case AssessmentType.sprint:
        return Icons.directions_run;
      case AssessmentType.squat:
        return Icons.fitness_center;
      default:
        return Icons.sports;
    }
  }

  @override
  Widget build(BuildContext context) {
    return Card(
      margin: const EdgeInsets.only(bottom: 12),
      elevation: 0,
      shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
      color: Colors.white,
      child: ListTile(
        contentPadding: const EdgeInsets.all(16),
        leading: CircleAvatar(
          backgroundColor: const Color(0xFF1B998B).withOpacity(0.1),
          child: Icon(_icon, color: const Color(0xFF1B998B)),
        ),
        title: Text(AssessmentType.label(type), style: const TextStyle(fontWeight: FontWeight.bold)),
        subtitle: Text(AssessmentType.instructions(type), maxLines: 2, overflow: TextOverflow.ellipsis),
        trailing: const Icon(Icons.chevron_right),
        onTap: () => Navigator.of(context).push(
          MaterialPageRoute(builder: (_) => RecordScreen(assessmentType: type)),
        ),
      ),
    );
  }
}

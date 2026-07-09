import 'dart:io';
import 'package:flutter/material.dart';
import 'package:image_picker/image_picker.dart';
import 'package:provider/provider.dart';

import '../providers/auth_provider.dart';
import '../services/api_service.dart';
import '../utils/app_config.dart';
import 'result_screen.dart';

/// Handles capturing/picking the assessment video and uploading it.
///
/// Uses `image_picker`'s camera mode for simplicity and broad device support.
/// For finer control over recording (e.g. an on-screen pose-alignment guide
/// while filming), swap this for the `camera` package's CameraController and
/// a custom capture UI — the upload logic below stays the same either way.
class RecordScreen extends StatefulWidget {
  final String assessmentType;
  const RecordScreen({super.key, required this.assessmentType});

  @override
  State<RecordScreen> createState() => _RecordScreenState();
}

class _RecordScreenState extends State<RecordScreen> {
  File? _videoFile;
  bool _uploading = false;
  String? _error;
  final _heightCtrl = TextEditingController(text: "170");

  Future<void> _pickFromCamera() async {
    final picker = ImagePicker();
    final file = await picker.pickVideo(
      source: ImageSource.camera,
      maxDuration: const Duration(seconds: 15),
    );
    if (file != null) setState(() => _videoFile = File(file.path));
  }

  Future<void> _pickFromGallery() async {
    final picker = ImagePicker();
    final file = await picker.pickVideo(source: ImageSource.gallery);
    if (file != null) setState(() => _videoFile = File(file.path));
  }

  Future<void> _upload() async {
    if (_videoFile == null) return;
    setState(() {
      _uploading = true;
      _error = null;
    });
    try {
      final auth = context.read<AuthProvider>();
      final assessment = await auth.api.uploadAssessment(
        videoFile: _videoFile!,
        assessmentType: widget.assessmentType,
        athleteHeightCm: double.tryParse(_heightCtrl.text) ?? 170.0,
      );
      if (mounted) {
        Navigator.of(context).pushReplacement(
          MaterialPageRoute(builder: (_) => ResultScreen(assessment: assessment)),
        );
      }
    } catch (e) {
      setState(() => _error = e is ApiException ? e.message : "Upload failed. Check your connection.");
    } finally {
      if (mounted) setState(() => _uploading = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: Text(AssessmentType.label(widget.assessmentType))),
      body: SafeArea(
        child: Padding(
          padding: const EdgeInsets.all(20),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Container(
                padding: const EdgeInsets.all(14),
                decoration: BoxDecoration(
                  color: const Color(0xFF1B998B).withOpacity(0.08),
                  borderRadius: BorderRadius.circular(12),
                ),
                child: Row(
                  children: [
                    const Icon(Icons.info_outline, color: Color(0xFF1B998B)),
                    const SizedBox(width: 10),
                    Expanded(child: Text(AssessmentType.instructions(widget.assessmentType))),
                  ],
                ),
              ),
              const SizedBox(height: 20),
              if (widget.assessmentType == AssessmentType.verticalJump) ...[
                TextField(
                  controller: _heightCtrl,
                  keyboardType: TextInputType.number,
                  decoration: const InputDecoration(
                    labelText: "Your height (cm) — improves accuracy",
                  ),
                ),
                const SizedBox(height: 20),
              ],
              Expanded(
                child: Center(
                  child: _videoFile == null
                      ? Column(
                          mainAxisSize: MainAxisSize.min,
                          children: [
                            const Icon(Icons.videocam_outlined, size: 72, color: Colors.black26),
                            const SizedBox(height: 12),
                            const Text("No video selected yet", style: TextStyle(color: Colors.black54)),
                          ],
                        )
                      : Column(
                          mainAxisSize: MainAxisSize.min,
                          children: [
                            const Icon(Icons.check_circle, color: Colors.green, size: 56),
                            const SizedBox(height: 8),
                            Text(_videoFile!.path.split('/').last, overflow: TextOverflow.ellipsis),
                          ],
                        ),
                ),
              ),
              if (_error != null) ...[
                Text(_error!, style: const TextStyle(color: Colors.red)),
                const SizedBox(height: 8),
              ],
              Row(
                children: [
                  Expanded(
                    child: OutlinedButton.icon(
                      onPressed: _uploading ? null : _pickFromCamera,
                      icon: const Icon(Icons.videocam),
                      label: const Text("Record"),
                    ),
                  ),
                  const SizedBox(width: 12),
                  Expanded(
                    child: OutlinedButton.icon(
                      onPressed: _uploading ? null : _pickFromGallery,
                      icon: const Icon(Icons.photo_library_outlined),
                      label: const Text("Gallery"),
                    ),
                  ),
                ],
              ),
              const SizedBox(height: 12),
              SizedBox(
                width: double.infinity,
                child: ElevatedButton(
                  onPressed: (_videoFile == null || _uploading) ? null : _upload,
                  child: _uploading
                      ? const SizedBox(
                          height: 20, width: 20,
                          child: CircularProgressIndicator(strokeWidth: 2, color: Colors.white),
                        )
                      : const Text("Analyze My Performance"),
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}

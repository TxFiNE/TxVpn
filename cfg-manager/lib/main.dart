import 'dart:convert';
import 'dart:io';
import 'package:archive/archive.dart';
import 'package:flutter/material.dart';
import 'package:path_provider/path_provider.dart';
import 'package:share_plus/share_plus.dart';

void main() => runApp(const TxCfgManagerApp());

const graphite = Color(0xFF77818C);

class TxCfgManagerApp extends StatefulWidget {
  const TxCfgManagerApp({super.key});
  @override
  State<TxCfgManagerApp> createState() => _TxCfgManagerAppState();
}

class _TxCfgManagerAppState extends State<TxCfgManagerApp> {
  ThemeMode mode = ThemeMode.system;
  @override
  Widget build(BuildContext context) => MaterialApp(
    debugShowCheckedModeBanner: false,
    title: 'TxVPN Config Manager',
    themeMode: mode,
    theme: ThemeData(useMaterial3: true, colorScheme: ColorScheme.fromSeed(seedColor: graphite), scaffoldBackgroundColor: const Color(0xFFF5F6F7)),
    darkTheme: ThemeData(useMaterial3: true, colorScheme: ColorScheme.fromSeed(seedColor: graphite, brightness: Brightness.dark), scaffoldBackgroundColor: const Color(0xFF101316)),
    home: ManagerHome(mode: mode, onModeChanged: (v) => setState(() => mode = v)),
  );
}

class ManagerHome extends StatefulWidget {
  const ManagerHome({super.key, required this.mode, required this.onModeChanged});
  final ThemeMode mode;
  final ValueChanged<ThemeMode> onModeChanged;
  @override
  State<ManagerHome> createState() => _ManagerHomeState();
}

class _ManagerHomeState extends State<ManagerHome> {
  final name = TextEditingController(text: 'My TxVPN config');
  final days = TextEditingController(text: '30');
  final quota = TextEditingController(text: '50');
  final devices = TextEditingController(text: '1');
  bool busy = false;

  @override
  void dispose() { name.dispose(); days.dispose(); quota.dispose(); devices.dispose(); super.dispose(); }

  int? positive(TextEditingController c) {
    final n = int.tryParse(c.text.trim());
    return n != null && n > 0 ? n : null;
  }

  Future<void> createZip() async {
    final d = positive(days), q = positive(quota), n = positive(devices);
    if (d == null || q == null || n == null || name.text.trim().isEmpty) {
      ScaffoldMessenger.of(context).showSnackBar(const SnackBar(content: Text('Enter a name and valid positive limits.')));
      return;
    }
    setState(() => busy = true);
    try {
      final now = DateTime.now().toUtc();
      final manifest = {
        'format': 'TxVPN-ZIP',
        'format_version': 1,
        'config_id': 'local-${now.microsecondsSinceEpoch}',
        'display_name': name.text.trim(),
        'created_at': now.toIso8601String(),
        'validity_days': d,
        'quota_gb': q,
        'allowed_devices': n,
        'status': 'template',
        'note': 'This is a policy template, not a working VPN credential. A trusted TxVPN backend must issue a signed profile and enforce limits.'
      };
      const profile = '# TxVPN profile template\n# Replace only with connection data from an authorized VPN provider.\n# No server credentials or passwords are included.\n';
      final archive = Archive()
        ..addFile(ArchiveFile('manifest.json', utf8.encode(jsonEncode(manifest)).length, utf8.encode(const JsonEncoder.withIndent('  ').convert(manifest))))
        ..addFile(ArchiveFile('profile.conf', utf8.encode(profile).length, utf8.encode(profile)));
      final bytes = ZipEncoder().encode(archive);
      if (bytes == null || bytes.isEmpty) throw Exception('ZIP encoding failed');
      final dir = await getTemporaryDirectory();
      final safeName = name.text.trim().replaceAll(RegExp(r'[^a-zA-Z0-9_-]+'), '_');
      final file = File('${dir.path}/${safeName.isEmpty ? 'txvpn-config' : safeName}.zip');
      await file.writeAsBytes(bytes, flush: true);
      await SharePlus.instance.share(ShareParams(files: [XFile(file.path)], text: 'TxVPN ZIP config template'));
      if (mounted) ScaffoldMessenger.of(context).showSnackBar(const SnackBar(content: Text('ZIP template created. It is not connectable until a backend issues a valid profile.')));
    } catch (e) {
      if (mounted) ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text('Could not create ZIP: $e')));
    } finally { if (mounted) setState(() => busy = false); }
  }

  Widget field(String label, String suffix, TextEditingController c, IconData icon) => Padding(
    padding: const EdgeInsets.only(bottom: 14),
    child: TextField(controller: c, keyboardType: suffix.isEmpty ? TextInputType.text : TextInputType.number, decoration: InputDecoration(labelText: label, suffixText: suffix.isEmpty ? null : suffix, prefixIcon: Icon(icon), border: OutlineInputBorder(borderRadius: BorderRadius.circular(15)))),
  );

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    return Scaffold(
      appBar: AppBar(title: const Text('TxVPN Config Manager', style: TextStyle(fontWeight: FontWeight.w700)), actions: [
        PopupMenuButton<ThemeMode>(tooltip: 'Appearance', onSelected: widget.onModeChanged, itemBuilder: (_) => const [
          PopupMenuItem(value: ThemeMode.system, child: Text('System theme')),
          PopupMenuItem(value: ThemeMode.light, child: Text('Light theme')),
          PopupMenuItem(value: ThemeMode.dark, child: Text('Dark theme')),
        ]),
      ]),
      body: Center(child: ConstrainedBox(constraints: const BoxConstraints(maxWidth: 560), child: ListView(padding: const EdgeInsets.all(20), children: [
        Card(child: Padding(padding: const EdgeInsets.all(20), child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: const [
          Icon(Icons.folder_zip_outlined, size: 36), SizedBox(height: 12),
          Text('ZIP config package', style: TextStyle(fontSize: 23, fontWeight: FontWeight.w800)),
          SizedBox(height: 6), Text('Create a portable ZIP package with a manifest and profile template.'),
        ]))),
        const SizedBox(height: 16),
        Card(child: Padding(padding: const EdgeInsets.all(20), child: Column(children: [
          field('Config name', '', name, Icons.drive_file_rename_outline),
          field('Validity period', 'Days', days, Icons.calendar_month_outlined),
          field('Data allowance', 'GB', quota, Icons.data_usage_outlined),
          field('Allowed devices', 'Devices', devices, Icons.devices_outlined),
          SizedBox(width: double.infinity, height: 52, child: FilledButton.icon(onPressed: busy ? null : createZip, icon: const Icon(Icons.share_outlined), label: Text(busy ? 'Creating…' : 'Create and share ZIP'))),
        ]))),
        const SizedBox(height: 16),
        const Card(child: Padding(padding: EdgeInsets.all(18), child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
          Icon(Icons.info_outline), SizedBox(width: 12), Expanded(child: Text('Important: this ZIP is a format/template test, not a live VPN subscription. Quota, expiry and device limits are only enforced by a trusted server. Real connection data must come from an authorized provider integration. Never put account passwords in this file.')),
        ]))),
        const SizedBox(height: 16),
        Center(child: Text('TxVPN • ZIP format v1', style: theme.textTheme.labelSmall)),
      ]))),
    );
  }
}

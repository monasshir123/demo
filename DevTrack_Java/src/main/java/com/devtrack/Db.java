package com.devtrack;
import java.sql.*;
public class Db {
 public static Connection get() throws SQLException { return DriverManager.getConnection("jdbc:sqlite:devtrack.db"); }
 public static void init(){ try(Connection c=get(); Statement s=c.createStatement()){
  s.execute("CREATE TABLE IF NOT EXISTS admin_users(id INTEGER PRIMARY KEY AUTOINCREMENT,name TEXT UNIQUE NOT NULL,created_at TEXT DEFAULT CURRENT_TIMESTAMP)");
  s.execute("CREATE TABLE IF NOT EXISTS languages(id INTEGER PRIMARY KEY AUTOINCREMENT,name TEXT UNIQUE NOT NULL,category TEXT DEFAULT 'Programming Language')");
  s.execute("CREATE TABLE IF NOT EXISTS topic_progress(user_id INTEGER NOT NULL,language_id INTEGER NOT NULL,topic TEXT NOT NULL,completed INTEGER DEFAULT 0,PRIMARY KEY(user_id,language_id,topic))");
  s.execute("CREATE TABLE IF NOT EXISTS coding_sessions(id INTEGER PRIMARY KEY AUTOINCREMENT,user_id INTEGER NOT NULL,language_id INTEGER NOT NULL,elapsed_seconds INTEGER DEFAULT 0,created_at TEXT DEFAULT CURRENT_TIMESTAMP,updated_at TEXT DEFAULT CURRENT_TIMESTAMP)");
  s.execute("CREATE TABLE IF NOT EXISTS saved_codes(id INTEGER PRIMARY KEY AUTOINCREMENT,user_id INTEGER NOT NULL,language_id INTEGER NOT NULL,topic TEXT DEFAULT '',title TEXT NOT NULL,code TEXT NOT NULL,created_at TEXT DEFAULT CURRENT_TIMESTAMP)");
  s.execute("CREATE TABLE IF NOT EXISTS app_settings(key TEXT PRIMARY KEY,value TEXT NOT NULL)");
  s.execute("INSERT OR IGNORE INTO app_settings(key,value) VALUES(\'admin_password_hash\',\'\')");
  s.execute("CREATE TABLE IF NOT EXISTS flow_diagrams(id INTEGER PRIMARY KEY AUTOINCREMENT,user_id INTEGER NOT NULL,title TEXT NOT NULL,diagram_data TEXT NOT NULL,updated_at TEXT DEFAULT CURRENT_TIMESTAMP,UNIQUE(user_id,title))");
  for(String n:new String[]{"C","C++","Java","Python","JavaScript","DSA"}){try(PreparedStatement p=c.prepareStatement("INSERT OR IGNORE INTO languages(name) VALUES(?)")){p.setString(1,n);p.executeUpdate();}}
 }catch(Exception e){throw new RuntimeException(e);} }
}

-- ──────────────────────────────────────────────────────────────────────────────
-- Server Inventory Management System - Database Schema
-- Run this file in MySQL to set up the database
-- ──────────────────────────────────────────────────────────────────────────────

CREATE DATABASE IF NOT EXISTS server_inventory;
USE server_inventory;

CREATE TABLE IF NOT EXISTS servers (
    id          INT AUTO_INCREMENT PRIMARY KEY,
    name        VARCHAR(100)  NOT NULL,
    ip_address  VARCHAR(45)   NOT NULL UNIQUE,
    os          VARCHAR(100)  NOT NULL,
    cpu_cores   INT           NOT NULL,
    ram_gb      DECIMAL(8,2)  NOT NULL,
    storage_tb  DECIMAL(8,2)  NOT NULL,
    location    VARCHAR(150)  NOT NULL,
    status      ENUM('Online','Offline','Maintenance') NOT NULL DEFAULT 'Online',
    owner       VARCHAR(100)  NOT NULL,
    notes       TEXT,
    created_at  DATETIME      DEFAULT CURRENT_TIMESTAMP,
    updated_at  DATETIME      DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- Sample data
INSERT INTO servers (name, ip_address, os, cpu_cores, ram_gb, storage_tb, location, status, owner, notes) VALUES
('Web Server 01',    '192.168.1.10', 'Ubuntu 22.04 LTS', 8,  32.00, 2.00,  'DC-US-East',  'Online',      'Alice Johnson', 'Primary web server'),
('DB Server 01',     '192.168.1.20', 'CentOS 8',         16, 64.00, 10.00, 'DC-US-East',  'Online',      'Bob Smith',     'Production database'),
('Backup Server',    '192.168.1.30', 'Debian 11',        4,  16.00, 50.00, 'DC-EU-West',  'Online',      'Carol White',   'Backup storage node'),
('Dev Server 01',    '192.168.2.10', 'Ubuntu 20.04 LTS', 4,  8.00,  1.00,  'On-Premise',  'Maintenance', 'Dave Lee',      'Dev environment'),
('Cache Server',     '192.168.1.40', 'Rocky Linux 8',    4,  32.00, 0.50,  'DC-US-West',  'Online',      'Eve Martinez',  'Redis cache cluster'),
('Legacy Server',    '10.0.0.50',    'Windows Server 2019', 8, 16.00, 4.00, 'On-Premise', 'Offline',     'Frank Brown',   'Scheduled for decommission');
